import sympy as sp

print("Úloha 1 – Symbolický výraz (kinetická energie)")

m, v = sp.symbols('m v')
E = 1/2 * m * v**2
print("Vzorec kinetické energie:", E)


print("\nÚloha 2 – Dosazování hodnot")

E_value = E.subs({m:1200, v:25})
print("Dosazeno:", E_value)
print("Numerický výsledek:", E_value.evalf())


print("\nÚloha 3 – Zjednodušování výrazů")

A, B = sp.symbols('A B')
expr = (A + B)**2 - (A**2 + 2*A*B)

expanded = sp.expand(expr)
simplified = sp.simplify(expr)

print("Expand:", expanded)
print("Simplify:", simplified)


print("\nÚloha 4 – Rozklad výrazu")

x = sp.symbols('x')
expr2 = x**2 - 25
factored = sp.factor(expr2)

print("Rozklad:", factored)


print("\nÚloha 5 – Řešení rovnice s = vt")

s, v, t = sp.symbols('s v t')
eq = sp.Eq(s, v*t)

solution_t = sp.solve(eq, t)
print("t =", solution_t)

time_value = solution_t[0].subs({s:150, v:75})
print("Čas:", time_value)


print("\nÚloha 6 – Kvadratická rovnice")

t = sp.symbols('t')
h = -5*t**2 + 20*t

solution = sp.solve(h, t)
print("Časy kdy h = 0:", solution)


print("\nÚloha 7 – Soustava rovnic")

s, t = sp.symbols('s t')

eq1 = sp.Eq(3*s + 2*t, 44)
eq2 = sp.Eq(2*s + 5*t, 46)

solution = sp.solve((eq1, eq2), (s, t))
print("Cena sešitu a tužky:", solution)


print("\nÚloha 8 – Ohmův zákon")

U, R, I = sp.symbols('U R I')

eq = sp.Eq(U, R*I)

R_solution = sp.solve(eq, R)
I_solution = sp.solve(eq, I)

print("R =", R_solution)
print("I =", I_solution)


print("\nÚloha 9 – Hustota")

rho, m, V = sp.symbols('rho m V')

eq = sp.Eq(rho, m/V)

m_solution = sp.solve(eq, m)
print("m =", m_solution)

m_value = m_solution[0].subs({rho:7800, V:0.002})
print("Hmotnost:", m_value.evalf())


print("\nÚloha 10 – Rozvoj výrazu")

p, q = sp.symbols('p q')

expr = (p + q)**3
expanded = sp.expand(expr)

print("Expand:", expanded)


print("\nÚloha 11 – Ověření rovnosti")

a, b = sp.symbols('a b')

expr1 = (a + b)**2
expr2 = a**2 + 2*a*b + b**2

check = sp.simplify(expr1 - expr2)
print("Výsledek:", check)


print("\nÚloha 12 – Průměrná rychlost")

v, s, t = sp.symbols('v s t')

eq = sp.Eq(v, s/t)

s_solution = sp.solve(eq, s)
t_solution = sp.solve(eq, t)

print("s =", s_solution)
print("t =", t_solution)


print("\nÚloha 13 – Kontrola řešení")

x = sp.symbols('x')

eq = sp.Eq(3*x + 7, 25)
solution = sp.solve(eq, x)

print("x =", solution)

check = eq.subs(x, solution[0])
print("Kontrola:", check)


print("\nÚloha 14 – Cena objednávky")

p, q, d, C = sp.symbols('p q d C')

eq = sp.Eq(C, p*q + d)

q_solution = sp.solve(eq, q)

q_value = q_solution[0].subs({C:550, p:45, d:100})
print("Počet kusů:", q_value)


print("\nÚloha 15 – Vlastní příklad")

# výpočet obsahu kruhu
r = sp.symbols('r')

S = sp.pi * r**2

print("Obsah kruhu:", S)

value = S.subs(r, 5)
print("Obsah pro r = 5:", value.evalf())