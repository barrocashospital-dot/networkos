from networkos_agent.__main__ import main


def test_agent_starts(capsys):
    main()

    assert "NetworkOS Agent" in capsys.readouterr().out
