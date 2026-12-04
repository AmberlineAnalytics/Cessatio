CXX ?= c++
PREFIX ?= /usr/local
BUILD ?= build
OPENSSL_PKG := $(shell pkg-config --exists 'openssl >= 3' && echo openssl)
JSON_INCLUDE ?= $(BUILD)/include
CPPFLAGS += -Iinclude -I$(JSON_INCLUDE) $(shell pkg-config --cflags $(OPENSSL_PKG))
CXXFLAGS ?= -O2 -g
CXXFLAGS += -std=c++17 -Wall -Wextra -Wpedantic -pthread
LDLIBS += $(shell pkg-config --libs $(OPENSSL_PKG)) -pthread
SOURCES := $(wildcard src/*.cpp)
OBJECTS := $(patsubst src/%.cpp,$(BUILD)/%.o,$(SOURCES))
HEADER := $(JSON_INCLUDE)/nlohmann/json.hpp
.PHONY: all install test test-agents example
all: $(BUILD)/cessatio-cpp

$(BUILD)/cessatio-cpp: $(OBJECTS)
	$(CXX) $(LDFLAGS) $^ $(LDLIBS) -o $@

$(BUILD)/%.o: src/%.cpp $(HEADER)
	@test -n "$(OPENSSL_PKG)" || (echo 'OpenSSL 3 development files and pkg-config are required' >&2; exit 1)
	@mkdir -p $(BUILD)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -MMD -MP -c $< -o $@

$(BUILD)/include/nlohmann/json.hpp:
	@mkdir -p $(@D)
	curl -fsSL --retry 3 https://raw.githubusercontent.com/nlohmann/json/v3.11.3/single_include/nlohmann/json.hpp -o $@.tmp
	@test "$$(openssl dgst -sha256 -r $@.tmp | cut -d' ' -f1)" = "9bea4c8066ef4a1c206b2be5a36302f8926f7fdc6087af5d20b417d0cf103ea6"
	mv $@.tmp $@

install: all
	install -d "$(DESTDIR)$(PREFIX)/bin"
	install -m 755 $(BUILD)/cessatio-cpp "$(DESTDIR)$(PREFIX)/bin/"
$(BUILD)/assert-results: tests/assert-results.cpp $(HEADER)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $< -o $@

$(BUILD)/bad-plugin: tests/bad-plugin.cpp $(HEADER)
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $< -o $@

example: $(BUILD)/owned-plugin

$(BUILD)/owned-plugin: examples/owned-plugin.cpp $(BUILD)/core.o
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $^ $(LDLIBS) -o $@

$(BUILD)/oci-observer-test: tests/oci-observer.cpp src/oci_observer.hpp $(BUILD)/core.o
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $< $(BUILD)/core.o $(LDLIBS) -o $@

$(BUILD)/sink-eof-test: tests/sink-eof.cpp $(BUILD)/core.o $(BUILD)/world.o
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $^ $(LDLIBS) -o $@

test: all example $(BUILD)/assert-results $(BUILD)/bad-plugin $(BUILD)/oci-observer-test $(BUILD)/sink-eof-test
	$(BUILD)/sink-eof-test
	$(BUILD)/oci-observer-test
	sh tests/smoke.sh $(abspath $(BUILD)/cessatio-cpp)

# Agent trials: needs python3 and the repository checkout around native/cpp.
test-agents: all
	sh tests/agents.sh $(abspath $(BUILD)/cessatio-cpp)

-include $(OBJECTS:.o=.d)
