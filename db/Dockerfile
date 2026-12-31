# Postgres 16 + pgvector on the same alpine base as before. The official pgvector image is
# Debian, and moving an existing data volume from musl to glibc breaks text indexes.
FROM postgres:16-alpine AS build
RUN apk add --no-cache build-base
ADD https://github.com/pgvector/pgvector/archive/refs/tags/v0.8.7.tar.gz /tmp/pgvector.tar.gz
RUN cd /tmp && tar xzf pgvector.tar.gz && cd pgvector-0.8.7 \
  && make OPTFLAGS="" with_llvm=no && make install with_llvm=no

FROM postgres:16-alpine
COPY --from=build /usr/local/lib/postgresql/vector.so /usr/local/lib/postgresql/
COPY --from=build /usr/local/share/postgresql/extension/vector* /usr/local/share/postgresql/extension/
