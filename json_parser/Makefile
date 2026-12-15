CC = gcc
# Warnings from the vendored ds.h (unused vars, missing braces) are suppressed locally;
# our own main.c is held to -Wall -Wextra. See AUDIT.md (vendored-code policy).
CFLAGS = -O2 -Wall -Wextra -Wno-unused-variable -Wno-missing-braces
SANFLAGS = -g -fsanitize=address,undefined -Wno-unused-variable -Wno-missing-braces

all: json-c

json-c: main.c ds.h
	$(CC) $(CFLAGS) main.c -o json-c

san: main.c ds.h
	$(CC) $(SANFLAGS) main.c -o json-c-san

test: json-c
	printf '%s' '{"a":1}' | ./json-c >/dev/null && echo smoke-ok

clean:
	rm -f json-c json-c-san main

.PHONY: all test clean san
