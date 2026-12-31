# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Unix install contract. GNU make reads GNUmakefile first; the developer
# tasks come from Makefile. The launcher needs the Python package itself,
# which pip installs, in the python3 on PATH.
#
#   make install                      to /usr/local
#   make PREFIX=$HOME/.local install  per user
#   make DESTDIR=/tmp/stage install   staged, for packagers
#   make uninstall                    with the same PREFIX and DESTDIR

GNUMAKEFILE_LOADED := 1
include Makefile

PREFIX  ?= /usr/local
BINDIR  ?= $(PREFIX)/bin
MANDIR  ?= $(PREFIX)/share/man/man1
INSTALL ?= install
BUILD   ?= build

# Every program pyproject.toml puts on somebody's PATH, as name=module:function.
ENTRIES  := $(shell sed -n '/^\[tool\.poetry\.scripts\]/,/^$$/s/^\([a-z0-9-]*\) = "\(.*\)"/\1=\2/p' pyproject.toml)
PROGRAMS := $(foreach entry,$(ENTRIES),$(firstword $(subst =, ,$(entry))))

.PHONY: all install uninstall man-check wheel-man wheel-check

all: man ## Build the manual pages

install: all ## Install the launchers and manual pages under DESTDIR/PREFIX
	$(INSTALL) -d $(DESTDIR)$(BINDIR) $(DESTDIR)$(MANDIR) $(BUILD)/bin
	@set -e; for entry in $(ENTRIES); do \
		program=$${entry%%=*}; target=$${entry#*=}; \
		printf '%s\n' '#!/usr/bin/env python3' 'import sys' '' \
			"from $${target%%:*} import $${target#*:}" '' \
			"sys.exit($${target#*:}())" > $(BUILD)/bin/$$program; \
		$(INSTALL) -m 755 $(BUILD)/bin/$$program $(DESTDIR)$(BINDIR)/$$program; \
		$(INSTALL) -m 644 $(BUILD)/man/$$program.1 $(DESTDIR)$(MANDIR)/$$program.1; \
	done

uninstall: ## Remove what install put under DESTDIR/PREFIX
	rm -f $(foreach p,$(PROGRAMS),$(DESTDIR)$(BINDIR)/$(p) $(DESTDIR)$(MANDIR)/$(p).1)

man-check: ## Fail when an installed program has no manual page, or man complains
	rm -rf $(BUILD)/stage
	$(MAKE) --no-print-directory DESTDIR=$(BUILD)/stage install
	@set -e; for program in $(PROGRAMS); do \
		page=$(BUILD)/stage$(MANDIR)/$$program.1; \
		test -s $$page || { echo "no manual page: $$program"; exit 1; }; \
		said=$$(man --warnings -E UTF-8 -l -Tutf8 -Z $$page 2>&1 >/dev/null) || true; \
		test -z "$$said" || { echo "$$page: $$said"; exit 1; }; \
		echo "ok $$page"; \
	done

# poetry-core packs whatever pyproject.toml includes. In a wheel, what stands
# under <name>-<version>.data/data is unpacked below the prefix (that is the
# wheel format), so the pages arrive in share/man/man1. `poetry build` alone
# makes a wheel without them: run `make wheel-man` first.
DIST       ?= dist
WHEEL_NAME := pacs008
WHEEL_VER  := $(shell sed -n 's/^version = "\([0-9.]*\)"$$/\1/p' pyproject.toml)
WHEEL_MAN  := $(WHEEL_NAME)-$(WHEEL_VER).data/data/share/man/man1

wheel-man: man ## Put the manual pages where the build packs them into the wheel
	rm -rf $(WHEEL_NAME)-*.data
	$(INSTALL) -d $(WHEEL_MAN)
	$(INSTALL) -m 644 $(foreach p,$(PROGRAMS),$(BUILD)/man/$(p).1) $(WHEEL_MAN)

wheel-check: ## Fail when the wheel in DIST lacks the page of a program
	@set -e; for program in $(PROGRAMS); do \
		$(MAN_PYTHON) -m zipfile -l $(DIST)/$(WHEEL_NAME)-$(WHEEL_VER)-*.whl \
			| grep -F "$(WHEEL_MAN)/$$program.1 " \
			|| { echo "no manual page in the wheel: $$program"; exit 1; }; \
	done
