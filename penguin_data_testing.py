import pytest
from penguin_functions import m_o_l ,m_d ,p_d 

#1) Testing mean of simple list 
def test_mean_of_simple_list():
  assert m_o_l([10,16,27])== 17

#2) Testing that the Mean of the emptylist should be showing none 
def test_mean_of_empty_list_returns_none():
  assert m_o_l([]) is None 

#3) Testing the mass difference b/w male & female penguins with 2 cases
#Case 1:- Males are heavier
def test_mass_difference_positive():
  assert m_d(4025,3041) == 700

#Case 2 :- Females are heavier
def test_mass_difference_negative():
  assert m_d(3041,4025) == -700

#4) Zero Female Mean Mass raises error
def test_percentage_difference_zero_female_mean_raises_error():
  with pytest.raises(ValueError):
    p_d(4000,0)

