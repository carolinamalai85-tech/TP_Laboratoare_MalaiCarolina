from windows.inventar import Eveniment, Inventar, Proces


def test_proces_din_temp_e_suspect():
    p = Proces(1, "x.exe", "ana", "C:\\Users\\ana\\AppData\\Local\\Temp\\x.exe")
    assert p.e_suspect() is True


def test_proces_din_windows_nu_e_suspect():
    p = Proces(2, "svchost.exe", "SYSTEM", "C:\\Windows\\System32\\svchost.exe")
    assert p.e_suspect() is False


def test_eveniment_suspect_dupa_id_sau_nivel():
    e_id = Eveniment(4625, "warning", "Security", "administrator", "An account failed to log on")
    e_crit = Eveniment(9999, "critical", "System", "SYSTEM", "Critical failure")
    e_ok = Eveniment(4624, "info", "Security", "ana", "An account was successfully logged on")

    assert e_id.e_suspect() is True
    assert e_crit.e_suspect() is True
    assert e_ok.e_suspect() is False


def test_inventar_suspecte_si_pe_user():
    p1 = Proces(4, "System", "SYSTEM", "C:\\Windows\\System32\\ntoskrnl.exe")
    p2 = Proces(3890, "svch0st.exe", "ana", "C:\\Users\\ana\\AppData\\Roaming\\svch0st.exe")
    inv = Inventar([p1, p2])

    assert len(inv) == 2
    assert inv.suspecte() == [p2]
    assert inv.pe_user() == {
        "SYSTEM": ["System"],
        "ana": ["svch0st.exe"],
    }