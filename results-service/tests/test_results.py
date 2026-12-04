from app.models import Candidate, Vote


def test_health_returns_healthy(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_get_results_returns_vote_totals(client, db_session):
    first = Candidate(id=1, name="Candidate A")
    second = Candidate(id=2, name="Candidate B")
    db_session.add_all([first, second])
    db_session.flush()
    db_session.add_all(
        [
            Vote(candidate_id=first.id),
            Vote(candidate_id=first.id),
            Vote(candidate_id=second.id),
        ]
    )
    db_session.commit()

    response = client.get("/results")

    assert response.status_code == 200
    assert response.json() == [
        {
            "candidate_id": first.id,
            "candidate_name": "Candidate A",
            "vote_count": 2,
        },
        {
            "candidate_id": second.id,
            "candidate_name": "Candidate B",
            "vote_count": 1,
        },
    ]


def test_get_results_returns_empty_list_without_candidates(client):
    response = client.get("/results")

    assert response.status_code == 200
    assert response.json() == []


def test_database_error_returns_503(database_error_client):
    response = database_error_client.get("/results")

    assert response.status_code == 503
    assert response.json() == {"detail": "Database is unavailable"}
