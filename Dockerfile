ARG PYTHON_VERSION=3.13
ARG PYROOT=/pyroot
ARG CODE_DIR=/code
ARG PYTHON_DIR=/python

ARG DEBIAN_VERSION="13-slim@sha256:282702dac844f3030e10c3cfbfd9629a54345ac7980b296da69d8a3797a4d91b"
ARG UV_VERSION="0.9.5@sha256:f459f6f73a8c4ef5d69f4e6fbbdb8af751d6fa40ec34b39a1ab469acd6e289b7"


FROM ghcr.io/astral-sh/uv:${UV_VERSION} AS uv_base


FROM debian:${DEBIAN_VERSION} AS base

ARG PYROOT
ARG CODE_DIR

ENV PYTHONUSERBASE=$PYROOT
ENV PATH=$PATH:$PYTHONUSERBASE/bin

RUN apt update -y && apt install -y build-essential libpq-dev

COPY gunicorn.conf.py uv.lock pyproject.toml ${CODE_DIR}/
COPY app ${CODE_DIR}/app

WORKDIR $CODE_DIR


FROM base AS venv

ARG PYROOT
ARG PYTHON_DIR
ARG PYTHON_VERSION
ARG CODE_DIR

ENV UV_PROJECT_ENVIRONMENT=$PYROOT
ENV UV_PYTHON_INSTALL_DIR=$PYTHON_DIR

COPY --from=uv_base /uv /uvx /bin/

RUN uv venv --python $PYTHON_VERSION

WORKDIR $CODE_DIR

RUN uv sync --frozen

ENV UV_PYTHON_DOWNLOADS=never


FROM venv AS testing

RUN uv sync --frozen --dev

RUN apt install -y vim curl


FROM base AS app

ARG PYROOT
ARG PYTHON_DIR

# Cleanup prod image

RUN rm -r /var/cache/apt

COPY --from=venv $PYROOT $PYROOT
COPY --from=venv $PYTHON_DIR $PYTHON_DIR

RUN rm $PYROOT/bin/deactivate* ; rm $PYROOT/bin/activate*; \
    rm $PYROOT/CACHEDIR.TAG ; rm $PYROOT/.gitignore

CMD ["gunicorn", "-b", "0.0.0.0:8000"]
