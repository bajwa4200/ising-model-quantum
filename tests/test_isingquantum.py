from isingquantum.core import ising_ground_energy

def test_ising_energy():
    e = ising_ground_energy(3)
    assert e < 0
