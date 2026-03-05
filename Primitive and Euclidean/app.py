import math
from flask import Flask, render_template, request

app = Flask(__name__)

# --- FUNCTION 1: EUCLIDEAN ALGORITHM ---
def get_euclidean_steps(a, b):
    steps = []
    curr_a, curr_b = abs(a), abs(b)
    if curr_b > curr_a:
        curr_a, curr_b = curr_b, curr_a

    while curr_b != 0:
        q = curr_a // curr_b
        r = curr_a % curr_b
        steps.append(f"{curr_a} = ({q} × {curr_b}) + {r}")
        curr_a, curr_b = curr_b, r
    return curr_a, steps

# --- FUNCTION 2: ALL PRIMITIVE ROOTS ---
def find_all_primitive_roots(p):
    if p < 2: return None, ["Number must be > 1"]
    # Check primality
    for i in range(2, int(math.sqrt(p)) + 1):
        if p % i == 0:
            return None, [f"{p} is not a prime number. Primitive roots exist for prime moduli."]

    phi = p - 1
    steps = [f"1. φ({p}) = {phi}"]

    # Get prime factors of phi
    factors = set()
    temp_phi = phi
    d = 2
    while d * d <= temp_phi:
        if temp_phi % d == 0:
            factors.add(d)
            while temp_phi % d == 0: temp_phi //= d
        d += 1
    if temp_phi > 1: factors.add(temp_phi)
    steps.append(f"2. Prime factors of φ({p}): {sorted(list(factors))}")

    # Find the SMALLEST primitive root first
    smallest_g = None
    for g in range(2, p):
        is_root = True
        for f in factors:
            if pow(g, phi // f, p) == 1:
                is_root = False
                break
        if is_root:
            smallest_g = g
            break

    if smallest_g is None:
        return None, ["No primitive root found."]

    steps.append(f"3. Smallest primitive root found: {smallest_g}")

    # Find ALL primitive roots using (smallest_g^k mod p) where gcd(k, phi) == 1
    all_roots = []
    roots_logic = []
    for k in range(1, phi + 1):
        if math.gcd(k, phi) == 1:
            root = pow(smallest_g, k, p)
            all_roots.append(root)
            roots_logic.append(f"gcd({k}, {phi})=1 ➔ {smallest_g}^{k} ≡ {root} (mod {p})")

    steps.append(f"4. Total primitive roots found: {len(all_roots)}")
    steps.extend(roots_logic)

    return sorted(all_roots), steps

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    if request.method == "POST":
        num1 = int(request.form.get("num1", 0))
        num2 = int(request.form.get("num2", 0))
        p = int(request.form.get("prime", 0))

        gcd_val, gcd_steps = get_euclidean_steps(num1, num2)
        roots_list, root_steps = find_all_primitive_roots(p)

        results = {
            "gcd": {"val": gcd_val, "steps": gcd_steps},
            "roots": {"list": roots_list, "steps": root_steps}
        }
    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)


