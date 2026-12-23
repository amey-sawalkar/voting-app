import pytest

from app.models import Candidate, Vote
from unittest.mock import patch
from app.routes import voting


def test_health_returns_healthy(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "database": "connected",
    }


def test_get_candidates_returns_candidates_in_id_order(client, db_session):
    db_session.add_all(
        [
            Candidate(id=2, name="Candidate B"),
            Candidate(id=1, name="Candidate A"),
        ]
    )
    db_session.commit()

    response = client.get("/candidates")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Candidate A"},
        {"id": 2, "name": "Candidate B"},
    ]


def test_cast_vote_for_existing_candidate(client, db_session):
    candidate = Candidate(name="Candidate A")
    db_session.add(candidate)
    db_session.commit()

    response = client.post("/votes", json={"candidate_id": candidate.id})

    assert response.status_code == 200
    assert response.json() == {"message": "Vote cast successfully"}
    assert db_session.query(Vote).count() == 1
    assert db_session.query(Vote).one().candidate_id == candidate.id


def test_cast_vote_for_unknown_candidate_returns_404(client):
    response = client.post("/votes", json={"candidate_id": 999})

    assert response.status_code == 404
    assert response.json() == {"detail": "Candidate not found"}


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"candidate_id": "not-an-integer"},
        {"candidate_id": None},
    ],
)
def test_invalid_vote_payload_returns_422(client, payload):
    response = client.post("/votes", json=payload)

    assert response.status_code == 422


@pytest.mark.parametrize(
    ("method", "path", "payload"),
    [
        ("get", "/candidates", None),
        ("post", "/votes", {"candidate_id": 1}),
    ],
)
def test_database_errors_return_503(
    database_error_client, method, path, payload
):
    response = database_error_client.request(method, path, json=payload)

    assert response.status_code == 503
    assert response.json() == {"detail": "Database is unavailable"}


def test_health_returns_503_when_database_unavailable(client):
    with patch.object(
        voting.engine,
        "connect",
        side_effect=SQLAlchemyError("database unavailable"),
    ):
        response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {
        "detail": {
            "status": "unhealthy",
            "database": "disconnected",
        }
    }
