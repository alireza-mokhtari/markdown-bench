FROM alpine:3.20
RUN apk add --no-cache cmake git build-base
WORKDIR /build
RUN git clone --depth=1 https://github.com/github/cmark-gfm.git && \
    cd cmark-gfm && mkdir -p build && cd build && cmake .. -DCMAKE_BUILD_TYPE=Release && make -j$(nproc) && make install
COPY runner.sh /runner
RUN chmod +x /runner
ENTRYPOINT ["/runner"]
