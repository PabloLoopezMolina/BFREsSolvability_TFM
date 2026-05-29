import numpy as np



CONJUNCTORS = {
    'product': {
        'name': 'Goguen (Product)',
        'conjunctor': lambda x, y: x * y,
        'implication': lambda x, z: 1.0 if x <= z else (z / x if x != 0 else 1.0),
        'latex_conj': r"x*y= x \cdot y",
        'latex_impl': r"z \nwarrow_P x = \begin{cases} 1 & \text{if } x \le z \\ \frac{z}{x} & \text{if } x > z \end{cases}",
        'tags': ['continuous_injective']
    },
    
    'godel': {
        'name': 'Godel (Minimum)',
        'conjunctor': lambda x, y: min(x, y),
        'implication': lambda x, z: 1.0 if x <= z else z,
        'latex_conj': r"x*y=\min(x, y)",
        'latex_impl': r"z \nwarrow_G x = \begin{cases} 1 & \text{if } x \leq z \\ z & \text{if } x > z \end{cases}",
        'tags': ['continuous']
    },
    
    'lukasiewicz': {
        'name': 'Lukasiewicz',
        'conjunctor': lambda x, y: max(0, x + y - 1),
        'implication': lambda x, z: min(1, 1 - x + z),
        'latex_conj': r"x*y=\max\{0, x + y - 1\}",
        'latex_impl': r"z \nwarrow x=\min \{1, 1 - x + z\}",
        'tags': ['continuous']
    },
    
    'drastic': {
        'name': 'Drastic',
        'conjunctor': lambda x, y: y if x == 1 else (x if y == 1 else 0),
        'implication': lambda x, z: z if x == 1 else 1.0,
        'latex_conj': r"x*y = \begin{cases} x & \text{if } y=1 \\ y & \text{if } x=1 \\ 0 & \text{otherwise} \end{cases}",
        'latex_impl': r"z \nwarrow_D x = \begin{cases} z & \text{if } x=1 \\ 1 & \text{if } x < 1 \end{cases}",
        'tags': []
    },

    'conjuntor_paper1': {
        'name': 'Conjunctor Paper 1',
        'conjunctor': lambda x, y: (1/4 * (x * (1 - y/2) + y)) if y <= 0.5 else (1 + x) / 2,
        'implication': lambda x, z: 1.0 if (1 + x) / 2 <= z else max(0,min((4 * z - x) / (1 - x / 2), 0.5)),
        'latex_conj': r"x * y = \begin{cases} \frac{1}{4}\left[x(1-\frac{y}{2}) + y\right] & \text{if } 0 \le y \le \frac{1}{2} \\ \frac{1+x}{2} & \text{if } \frac{1}{2} < y \le 1 \end{cases}",
        'latex_impl': r"z \nwarrow x = \begin{cases} 1 & \text{if } \frac{1+x}{2} \le z \\ \min\left\{ \frac{4z-x}{1-\frac{x}{2}}, \frac{1}{2} \right\} & \text{otherwise} \end{cases}",
        'tags': []
    }
}


def negation_P1_Ex6(x, max_n=100):
    if x >= 1.0: return 0.0
    for n in range(1, max_n + 1):
        a_n = 1 - 1/n
        a_next = 1 - 1/(n+1)
        if x < a_next:
            b_n = (a_n + a_next) / 2
            if x < b_n: return 1.0 / n
            else:       return (1.0 / n) - 2 * (x - b_n)
    return 0.0

NEGATIONS = {
    'standard': {
        'name': 'Standard Negation',
        'function': lambda x: 1 - x,
        'inverse': lambda y: 1 - y,
        'latex': r"\neg_S(x) = 1 - x",
        'tags': ['bijective']
    },
    'yager': {
        'name': 'Yager Negation (w=2)',
        'function': lambda x: (1 - x**2)**0.5,
        'inverse': lambda y: (1 - y**2)**0.5, 
        'latex': r"\neg_{Y,2}(x) = \sqrt{1 - x^2}",
        'tags': ['bijective']
    },
    'sugeno': {
        'name': 'Sugeno Negation (lambda=1)',
        'function': lambda x: (1 - x) / (1 + x),
        'inverse': lambda y: (1 - y) / (1 + y),
        'latex': r"\neg_{S,1}(x) = \frac{1-x}{1+x}",
        'tags': ['bijective']
    },

    'pseudo_standardneg': {
        'name': 'Pseudo-Standard Negation',
        'function': lambda x: 1.0 if x < 0.5 else 2 * (1 - x),
        'inverse': None, 
        'latex': r"\neg x = \begin{cases} 1 & \text{if } x < 0.5 \\ 2(1-x) & \text{if } x \geq 0.5 \end{cases}",
        'tags': ['continuous_surjective']
    },
    'negation_ex6': {
        'name': 'Continuous Surjective (Example 6)',
        'function': lambda x: negation_P1_Ex6(x, max_n=100),
        'inverse': None,
        'latex': r"\neg x= \left\{ \begin{array}{ccc} \dfrac{1}{n} & \hbox{ if } & x \in [a_n,b_n[  \\  \\ \dfrac{1}{n}-2(x-b_n) & \hbox{ if } & x \in [b_n,a_{n+1}[ \\ \\ 0 & \hbox{ if } & x=1 \end{array} \right.",
        'tags': ['continuous_surjective']
    },

    'product_negation': {
        'name': 'Product (Strict) Negation',
        'function': lambda x: 1.0 if x == 0 else 0.0,
        'inverse': None,
        'latex': r"\neg_P(x) = \begin{cases} 1 & \text{if } x=0 \\ 0 & \text{if } x>0 \end{cases}",
        'tags': []
    }
}



def build_yager_negation(w):
    if w <= 0: raise ValueError("Yager w must be > 0")
    return {
        'name': f'Yager Negation (w={w})',
        'function': lambda x, _w=w: (1 - x**_w)**(1/_w),
        'inverse': lambda y, _w=w: (1 - y**_w)**(1/_w),
        'latex': rf"\neg_{{Y{w}}}(x) = (1 - x^{{{w}}})^{{1/{w}}}",
        'tags': ['bijective']
    }

def build_sugeno_negation(lam):
    if lam <= -1: raise ValueError("Sugeno lambda must be > -1")
    return {
        'name': f'Sugeno Negation (lambda={lam})',
        'function': lambda x, _l=lam: (1 - x) / (1 + _l * x),
        'inverse': lambda y, _l=lam: (1 - y) / (1 + _l * y),
        'latex': rf"\neg_{{S{lam}}}(x) = \frac{{1-x}}{{1+{lam} x}}",
        'tags': ['bijective']
    }

def build_negation_p1family(n):
    if n <= 0: raise ValueError("Parameter n must be > 0")
    return {
        'name': f'Negation Paper 1 (n={n})',
        'function': lambda x, _n=n: (1 - x**_n) / (1 + x**_n),
        'inverse': lambda y, _n=n: ((1 - y) / (1 + y))**(1/_n),
        'latex': rf"\neg_{{n}}(x) = \frac{{1 - x^{{{n}}}}}{{1 + x^{{{n}}}}}",
        'tags': ['bijective']
    }

NEGATION_FAMILIES = {
    'yager_family': build_yager_negation,
    'sugeno_family': build_sugeno_negation,
    'negation_p1family': build_negation_p1family
}



def build_hamacher_conjunctor(lam):
    """ T-norma de Hamacher (lambda > 0) """
    if lam <= 0: raise ValueError("Hamacher parameter lambda must be > 0")
    
    def conjunctor(x, y, _l=lam):
        num = x * y
        den = _l + (1 - _l) * (x + y - num)
        return num / den if den != 0 else 0
    
    def implication(x, z, _l=lam):
        if x <= z: return 1.0
        den = x - (1 - _l) * z * (1 - x)
        if den <= 1e-9: return 1.0 
        return min(1.0, (z * (_l + (1 - _l) * x)) / den)

    return {
        'name': f'Hamacher Product (lambda={lam})',
        'conjunctor': conjunctor,
        'implication': implication,
        'latex_conj': rf"T^{{H}}_{{{lam}}}(x,y) = \frac{{xy}}{{{lam} + (1-{lam})(x+y-xy)}}",
        'latex_impl': rf"I^{{H}}_{{{lam}}}(x,z) = \begin{{cases}} 1 & \text{{if }} x \le z \\ \frac{{z({lam} + (1-{lam})x)}}{{x - (1-{lam})z(1-x)}} & \text{{otherwise}} \end{{cases}}",
        'tags': ['continuous_injective']
    }

def build_sugeno_weber_conjunctor(lam):
    """ T-norma de Sugeno-Weber (lambda > -1) """
    if lam <= -1: raise ValueError("Sugeno-Weber parameter lambda must be > -1")

    def conjunctor(x, y, _l=lam):
        val = (x + y - 1 + _l * x * y) / (1 + _l)
        return max(0.0, val)

    def implication(x, z, _l=lam):
        if x <= z: return 1.0
        num = z * (1 + _l) + 1 - x
        den = 1 + _l * x
        if den == 0: return 1.0 
        return min(1.0, num / den)

    return {
        'name': f'Sugeno-Weber T-norm (lambda={lam})',
        'conjunctor': conjunctor,
        'implication': implication,
        'latex_conj': rf"T^{{SW}}_{{{lam}}}(x,y) = \max \left( \frac{{x+y-1+{lam} xy}}{{1+{lam}}}, 0 \right)",
        'latex_impl': rf"I^{{SW}}_{{{lam}}}(x,z) = \min\left(1, \frac{{z(1+{lam}) + 1 - x}}{{1 + {lam} x}}\right)",
        'tags': ['continuous']
    }

def build_aczel_alsina_conjunctor(lam):
    """ T-norma de Aczél-Alsina (lambda > 0) """
    if lam <= 0: raise ValueError("Aczel-Alsina parameter lambda must be > 0")
    
 
    
    def conjunctor(x, y, _l=lam):
        fx, fy = float(x), float(y)
        
        if fx == 0 or fy == 0: return 0.0 
        
        term_x = (-np.log(fx))**_l
        term_y = (-np.log(fy))**_l
        return np.exp( - (term_x + term_y)**(1/_l) )

    def implication(x, z, _l=lam):
        fx, fz = float(x), float(z)
        
        if fx <= fz: return 1.0
        if fz == 0: return 0.0 
        
        term_z = (-np.log(fz))**_l
        term_x = (-np.log(fx))**_l
        
        diff = term_z - term_x
        if diff < 0: return 1.0
        
        return np.exp( - (diff)**(1/_l) )

    return {
        'name': f'Aczel-Alsina T-norm (lambda={lam})',
        'conjunctor': conjunctor,
        'implication': implication,
        'latex_conj': rf"T^{{AA}}_{{{lam}}}(x,y) = e^{{-\left((-\log x)^{{{lam}}} + (-\log y)^{{{lam}}}\right)^{{1/{lam}}}}}",
        'latex_impl': rf"I^{{AA}}_{{{lam}}}(x,z) = e^{{-\left((-\log z)^{{{lam}}} - (-\log x)^{{{lam}}}\right)^{{1/{lam}}}}}",
        'tags': ['continuous_injective']
    }

CONJUNCTOR_FAMILIES = {
    'hamacher_family': build_hamacher_conjunctor,
    'sugeno_weber_family': build_sugeno_weber_conjunctor,
    'aczel_alsina_family': build_aczel_alsina_conjunctor
}