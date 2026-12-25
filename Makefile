# Build every C++ search and check program into bin/, one binary per source file:
#   src/damage/damage.cpp -> bin/damage-damage,  verify/exact.cpp -> bin/verify-exact
# Needs g++ (C++17) with OpenMP and, for src/graphposet, the nauty library (Debian/Ubuntu: libnauty-dev).
#   make                      build everything (make -k -j8 to keep going past one failure)
#   make bin/damage-damage    build one program
CXX      ?= g++
CXXFLAGS ?= -O3 -march=native -std=c++17
LDLIBS   ?= -pthread -fopenmp
SRCS := $(shell find src verify -name '*.cpp')
name  = bin/$(subst /,-,$(patsubst src/%,%,$(basename $(1))))
BINS := $(foreach s,$(SRCS),$(call name,$(s)))

all: $(BINS)

define rule
$(call name,$(1)): $(1)
	@mkdir -p bin
	$$(CXX) $$(CXXFLAGS) -fopenmp -o $$@ $$< $$(LDLIBS) $(if $(findstring graphposet,$(1)),-I/usr/include/nauty -lnauty)
endef
$(foreach s,$(SRCS),$(eval $(call rule,$(s))))

.PHONY: all
