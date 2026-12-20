
'''
In the below we are using 3 functions and identifying the mean , Mass difference & % Mass difference b/w male & female penguins

mean_of_list --> m_o_l
mass_difference -->m_d
male_mean -->m_m
female_mean-->f_m
percent difference-->p_d
'''


#1) Identifying the Mean 
def m_o_l(values):
  if len(values)==0:
    return none
  return sum(values)/len(values)

#2) Mass difference b/w penguins based on sex
def m_d(m_m,f_m):
  return m_m - f_m

#3) Percentage mass difference b/w penguins
def p_d(m_m,f_m):
  if f_m==0:
    raise ValueError("Female Mean must not be Zero")
  return (m_m-f_m)/(f_m)*100

