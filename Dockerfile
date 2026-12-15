FROM gcc:13-bookworm AS build
WORKDIR /src
COPY json_parser/main.c json_parser/ds.h json_parser/Makefile ./
RUN make json-c

FROM debian:bookworm-slim
RUN useradd -m app
COPY --from=build /src/json-c /usr/local/bin/json-c
USER app
ENTRYPOINT ["json-c"]
