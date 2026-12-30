--
-- PostgreSQL database dump
--

\restrict XA9kBOJocgjMcDEiauZ6M4NAnSJqmUgeoH43HIxUu9neFB5rhdTWyN02A6EdZk8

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: candidates; Type: TABLE; Schema: public; Owner: voting_user
--

CREATE TABLE public.candidates (
    id integer NOT NULL,
    name character varying(100) NOT NULL
);


ALTER TABLE public.candidates OWNER TO voting_user;

--
-- Name: candidates_id_seq; Type: SEQUENCE; Schema: public; Owner: voting_user
--

CREATE SEQUENCE public.candidates_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.candidates_id_seq OWNER TO voting_user;

--
-- Name: candidates_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: voting_user
--

ALTER SEQUENCE public.candidates_id_seq OWNED BY public.candidates.id;


--
-- Name: votes; Type: TABLE; Schema: public; Owner: voting_user
--

CREATE TABLE public.votes (
    id integer NOT NULL,
    candidate_id integer NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP NOT NULL
);


ALTER TABLE public.votes OWNER TO voting_user;

--
-- Name: votes_id_seq; Type: SEQUENCE; Schema: public; Owner: voting_user
--

CREATE SEQUENCE public.votes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.votes_id_seq OWNER TO voting_user;

--
-- Name: votes_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: voting_user
--

ALTER SEQUENCE public.votes_id_seq OWNED BY public.votes.id;


--
-- Name: candidates id; Type: DEFAULT; Schema: public; Owner: voting_user
--

ALTER TABLE ONLY public.candidates ALTER COLUMN id SET DEFAULT nextval('public.candidates_id_seq'::regclass);


--
-- Name: votes id; Type: DEFAULT; Schema: public; Owner: voting_user
--

ALTER TABLE ONLY public.votes ALTER COLUMN id SET DEFAULT nextval('public.votes_id_seq'::regclass);


--
-- Data for Name: candidates; Type: TABLE DATA; Schema: public; Owner: voting_user
--

COPY public.candidates (id, name) FROM stdin;
1	Candidate A
2	Candidate B
3	Candidate C
\.


--
-- Data for Name: votes; Type: TABLE DATA; Schema: public; Owner: voting_user
--

COPY public.votes (id, candidate_id, created_at) FROM stdin;
1	1	2026-12-23 13:35:12.036072
2	1	2026-12-23 13:35:13.935378
3	2	2026-12-23 13:35:17.335315
4	2	2026-12-23 14:01:39.366223
5	3	2026-12-23 14:01:40.68246
6	1	2026-12-23 17:59:24.234619
7	3	2026-12-23 17:59:25.734463
8	2	2026-12-23 17:59:26.88656
9	1	2026-12-24 12:29:00.307804
10	2	2026-12-24 12:29:02.300566
11	2	2026-12-28 02:54:51.064097
\.


--
-- Name: candidates_id_seq; Type: SEQUENCE SET; Schema: public; Owner: voting_user
--

SELECT pg_catalog.setval('public.candidates_id_seq', 6, true);


--
-- Name: votes_id_seq; Type: SEQUENCE SET; Schema: public; Owner: voting_user
--

SELECT pg_catalog.setval('public.votes_id_seq', 11, true);


--
-- Name: candidates candidates_name_key; Type: CONSTRAINT; Schema: public; Owner: voting_user
--

ALTER TABLE ONLY public.candidates
    ADD CONSTRAINT candidates_name_key UNIQUE (name);


--
-- Name: candidates candidates_pkey; Type: CONSTRAINT; Schema: public; Owner: voting_user
--

ALTER TABLE ONLY public.candidates
    ADD CONSTRAINT candidates_pkey PRIMARY KEY (id);


--
-- Name: votes votes_pkey; Type: CONSTRAINT; Schema: public; Owner: voting_user
--

ALTER TABLE ONLY public.votes
    ADD CONSTRAINT votes_pkey PRIMARY KEY (id);


--
-- Name: votes votes_candidate_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: voting_user
--

ALTER TABLE ONLY public.votes
    ADD CONSTRAINT votes_candidate_id_fkey FOREIGN KEY (candidate_id) REFERENCES public.candidates(id);


--
-- PostgreSQL database dump complete
--

\unrestrict XA9kBOJocgjMcDEiauZ6M4NAnSJqmUgeoH43HIxUu9neFB5rhdTWyN02A6EdZk8

