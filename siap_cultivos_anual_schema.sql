--
-- PostgreSQL database dump
--

\restrict kJithkVQbx5cA8gsGrwTsZJu1LotADGrVDk4vZ4x0xYp7CRkv95Pjv0OIqTcIp2

-- Dumped from database version 16.16
-- Dumped by pg_dump version 16.16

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: siap_cultivos_anual; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.siap_cultivos_anual (
    year integer NOT NULL,
    state_id integer,
    state character varying(50),
    mun_id integer NOT NULL,
    municipality character varying(100) NOT NULL,
    cvegeo character varying(10) NOT NULL,
    cycle_id integer NOT NULL,
    cycle character varying(50) NOT NULL,
    water_regime_id integer NOT NULL,
    water_regime character varying(50) NOT NULL,
    crop_id integer NOT NULL,
    unit_id integer,
    crop character varying(100) NOT NULL,
    unit character varying(50),
    product_form character varying(50),
    planted_ha numeric(12,4),
    harvested_ha numeric(12,4),
    damaged_ha numeric(12,4),
    production numeric(14,4),
    yield numeric(10,4),
    value_mxn numeric(15,2),
    price_per_unit numeric(12,2),
    total_loss boolean,
    n_source_rows integer
);


--
-- Name: siap_cultivos_anual siap_cultivos_anual_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.siap_cultivos_anual
    ADD CONSTRAINT siap_cultivos_anual_pkey PRIMARY KEY (year, cvegeo, cycle_id, water_regime_id, crop_id);


--
-- Name: idx_siap_crop; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_siap_crop ON public.siap_cultivos_anual USING btree (crop);


--
-- Name: idx_siap_municipality; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_siap_municipality ON public.siap_cultivos_anual USING btree (municipality);


--
-- PostgreSQL database dump complete
--

\unrestrict kJithkVQbx5cA8gsGrwTsZJu1LotADGrVDk4vZ4x0xYp7CRkv95Pjv0OIqTcIp2
