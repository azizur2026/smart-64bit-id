--
-- PostgreSQL database dump
--

\restrict d50CadRyEgY1eZRcAS47w9Cq4W1gpOtXDOQPFQdF5fYaIClhXngnhFuPbjagfFd

-- Dumped from database version 16.16 (Debian 16.16-1.pgdg13+1)
-- Dumped by pg_dump version 16.16 (Debian 16.16-1.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: engine_a; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA engine_a;


--
-- Name: engine_b; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA engine_b;


--
-- Name: s64; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA s64;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: identity_records; Type: TABLE; Schema: engine_a; Owner: -
--

CREATE TABLE engine_a.identity_records (
    local_id bigint NOT NULL,
    hex character(16) NOT NULL,
    role smallint NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: identity_records; Type: TABLE; Schema: engine_b; Owner: -
--

CREATE TABLE engine_b.identity_records (
    local_id bigint NOT NULL,
    hex character(16) NOT NULL,
    role smallint NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: allocation_seq; Type: TABLE; Schema: s64; Owner: -
--

CREATE TABLE s64.allocation_seq (
    class_id smallint NOT NULL,
    engine_no integer NOT NULL,
    next_local bigint DEFAULT 0 NOT NULL
);


--
-- Name: app_binding; Type: TABLE; Schema: s64; Owner: -
--

CREATE TABLE s64.app_binding (
    app character varying(16) DEFAULT 'dolibarr'::character varying NOT NULL,
    contact_id bigint NOT NULL,
    class_id smallint NOT NULL,
    engine_no integer NOT NULL,
    hex character(16) NOT NULL,
    bound_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: class_property; Type: TABLE; Schema: s64; Owner: -
--

CREATE TABLE s64.class_property (
    class_id smallint NOT NULL,
    engine_no integer NOT NULL,
    local_id bigint NOT NULL,
    profile character varying(8) NOT NULL,
    role smallint NOT NULL,
    physical_id character varying(64) NOT NULL,
    hex character(16) NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    state character varying(16) DEFAULT 'allocated'::character varying NOT NULL,
    CONSTRAINT class_property_local_id_check CHECK (((local_id >= 0) AND (local_id <= 536870911))),
    CONSTRAINT class_property_role_check CHECK ((role = ANY (ARRAY[0, 1])))
);


--
-- Name: tombstones; Type: TABLE; Schema: s64; Owner: -
--

CREATE TABLE s64.tombstones (
    class_id smallint NOT NULL,
    engine_no integer NOT NULL,
    local_id bigint NOT NULL,
    retired_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: virtual_engines; Type: TABLE; Schema: s64; Owner: -
--

CREATE TABLE s64.virtual_engines (
    class_id smallint NOT NULL,
    engine_no integer NOT NULL,
    physical_id character varying(64) NOT NULL,
    active_profile character varying(8) DEFAULT 'v1.42'::character varying NOT NULL,
    reachable boolean DEFAULT true NOT NULL,
    generation_epoch bigint DEFAULT 1 NOT NULL,
    lifecycle_state character varying(32) DEFAULT 'STATE_ACTIVE'::character varying NOT NULL,
    local_watermark bigint DEFAULT 0 NOT NULL,
    allocator_ref character varying(64),
    lineage jsonb DEFAULT '[]'::jsonb NOT NULL,
    CONSTRAINT virtual_engines_class_id_check CHECK (((class_id >= 1) AND (class_id <= 8))),
    CONSTRAINT virtual_engines_engine_no_check CHECK (((engine_no >= 0) AND (engine_no <= 2097151)))
);


--
-- Name: identity_records identity_records_hex_key; Type: CONSTRAINT; Schema: engine_a; Owner: -
--

ALTER TABLE ONLY engine_a.identity_records
    ADD CONSTRAINT identity_records_hex_key UNIQUE (hex);


--
-- Name: identity_records identity_records_pkey; Type: CONSTRAINT; Schema: engine_a; Owner: -
--

ALTER TABLE ONLY engine_a.identity_records
    ADD CONSTRAINT identity_records_pkey PRIMARY KEY (local_id);


--
-- Name: identity_records identity_records_hex_key; Type: CONSTRAINT; Schema: engine_b; Owner: -
--

ALTER TABLE ONLY engine_b.identity_records
    ADD CONSTRAINT identity_records_hex_key UNIQUE (hex);


--
-- Name: identity_records identity_records_pkey; Type: CONSTRAINT; Schema: engine_b; Owner: -
--

ALTER TABLE ONLY engine_b.identity_records
    ADD CONSTRAINT identity_records_pkey PRIMARY KEY (local_id);


--
-- Name: allocation_seq allocation_seq_pkey; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.allocation_seq
    ADD CONSTRAINT allocation_seq_pkey PRIMARY KEY (class_id, engine_no);


--
-- Name: app_binding app_binding_hex_key; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.app_binding
    ADD CONSTRAINT app_binding_hex_key UNIQUE (hex);


--
-- Name: app_binding app_binding_pkey; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.app_binding
    ADD CONSTRAINT app_binding_pkey PRIMARY KEY (app, contact_id);


--
-- Name: class_property class_property_hex_key; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.class_property
    ADD CONSTRAINT class_property_hex_key UNIQUE (hex);


--
-- Name: class_property class_property_pkey; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.class_property
    ADD CONSTRAINT class_property_pkey PRIMARY KEY (class_id, engine_no, local_id);


--
-- Name: tombstones tombstones_pkey; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.tombstones
    ADD CONSTRAINT tombstones_pkey PRIMARY KEY (class_id, engine_no, local_id);


--
-- Name: virtual_engines virtual_engines_physical_id_key; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.virtual_engines
    ADD CONSTRAINT virtual_engines_physical_id_key UNIQUE (physical_id);


--
-- Name: virtual_engines virtual_engines_pkey; Type: CONSTRAINT; Schema: s64; Owner: -
--

ALTER TABLE ONLY s64.virtual_engines
    ADD CONSTRAINT virtual_engines_pkey PRIMARY KEY (class_id, engine_no);


--
-- PostgreSQL database dump complete
--

\unrestrict d50CadRyEgY1eZRcAS47w9Cq4W1gpOtXDOQPFQdF5fYaIClhXngnhFuPbjagfFd

