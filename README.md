Last updated: 2026-12-08

# مكتبة kyber_py للغة APL

مكتبة kyber_py للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kyber_py`.

## التثبيت

```
عمار مكتبة تحميل kyber_py
```

أو من داخل مشروعك:

```apl
استورد kyber_py
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kyber_py`، فلازم تكون متسطبة:

```
pip install kyber-py
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 62، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود` | `kyber_py.polynomials.polynomials_generic.GenericPolynomial` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_ريدوك_كويفيسينتس` | `kyber_py.polynomials.polynomials_generic.GenericPolynomial.reduce_coefficients` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج` | `kyber_py.polynomials.polynomials_generic.GenericPolynomialRing` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج_جين` | `kyber_py.polynomials.polynomials_generic.GenericPolynomialRing.gen` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج_زيرو` | `kyber_py.polynomials.polynomials_generic.GenericPolynomialRing.zero` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج_عشوائي_يليمينت` | `kyber_py.polynomials.polynomials_generic.GenericPolynomialRing.random_element` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_هل_زيرو` | `kyber_py.polynomials.polynomials_generic.GenericPolynomial.is_zero` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_هل_كونستانت` | `kyber_py.polynomials.polynomials_generic.GenericPolynomial.is_constant` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود` | `kyber_py.polynomials.polynomials.Polynomial` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_NTT` | `kyber_py.polynomials.polynomials.PolynomialNTT` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_NTT_إلى_نت` | `kyber_py.polynomials.polynomials.PolynomialNTT.to_ntt` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_NTT_فروم_نت` | `kyber_py.polynomials.polynomials.PolynomialNTT.from_ntt` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_إلى_نت` | `kyber_py.polynomials.polynomials.Polynomial.to_ntt` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_ديكومبريس` | `kyber_py.polynomials.polynomials.Polynomial.decompress` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج` | `kyber_py.polynomials.polynomials.PolynomialRing` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج_ديكود` | `kyber_py.polynomials.polynomials.PolynomialRing.decode` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج_كبد` | `kyber_py.polynomials.polynomials.PolynomialRing.cbd` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج_نت_عينة` | `kyber_py.polynomials.polynomials.PolynomialRing.ntt_sample` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_فروم_نت` | `kyber_py.polynomials.polynomials.Polynomial.from_ntt` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_كومبريس` | `kyber_py.polynomials.polynomials.Polynomial.compress` | دالة |
| `كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_ينكود` | `kyber_py.polynomials.polynomials.Polynomial.encode` | دالة |
| `كيبير_بي_كيبير_كيبير_كيبير` | `kyber_py.kyber.kyber.Kyber` | دالة |
| `كيبير_بي_كيبير_كيبير_كيبير_ديكابس` | `kyber_py.kyber.kyber.Kyber.decaps` | دالة |
| `كيبير_بي_كيبير_كيبير_كيبير_ضبط_دربج_سيد` | `kyber_py.kyber.kyber.Kyber.set_drbg_seed` | دالة |
| `كيبير_بي_كيبير_كيبير_كيبير_كيجين` | `kyber_py.kyber.kyber.Kyber.keygen` | دالة |
| `كيبير_بي_كيبير_كيبير_كيبير_ينكابس` | `kyber_py.kyber.kyber.Kyber.encaps` | دالة |
| `كيبير_بي_مل_كيم_بكس_دك_إلى_بيم` | `kyber_py.ml_kem.pkcs.dk_to_pem` | دالة |
| `كيبير_بي_مل_كيم_بكس_دك_إلى_دير` | `kyber_py.ml_kem.pkcs.dk_to_der` | دالة |
| `كيبير_بي_مل_كيم_بكس_دك_فروم_بيم` | `kyber_py.ml_kem.pkcs.dk_from_pem` | دالة |
| `كيبير_بي_مل_كيم_بكس_دك_فروم_دير` | `kyber_py.ml_kem.pkcs.dk_from_der` | دالة |
| `كيبير_بي_مل_كيم_بكس_يك_إلى_بيم` | `kyber_py.ml_kem.pkcs.ek_to_pem` | دالة |
| `كيبير_بي_مل_كيم_بكس_يك_إلى_دير` | `kyber_py.ml_kem.pkcs.ek_to_der` | دالة |
| `كيبير_بي_مل_كيم_بكس_يك_فروم_بيم` | `kyber_py.ml_kem.pkcs.ek_from_pem` | دالة |
| `كيبير_بي_مل_كيم_بكس_يك_فروم_دير` | `kyber_py.ml_kem.pkcs.ek_from_der` | دالة |
| `كيبير_بي_مل_كيم_مل_كيم_ML_KEM` | `kyber_py.ml_kem.ml_kem.ML_KEM` | دالة |
| `كيبير_بي_مل_كيم_مل_كيم_ML_KEM_ديكابس` | `kyber_py.ml_kem.ml_kem.ML_KEM.decaps` | دالة |
| `كيبير_بي_مل_كيم_مل_كيم_ML_KEM_ضبط_دربج_سيد` | `kyber_py.ml_kem.ml_kem.ML_KEM.set_drbg_seed` | دالة |
| `كيبير_بي_مل_كيم_مل_كيم_ML_KEM_كيجين` | `kyber_py.ml_kem.ml_kem.ML_KEM.keygen` | دالة |
| `كيبير_بي_مل_كيم_مل_كيم_ML_KEM_مفتاح_ديريف` | `kyber_py.ml_kem.ml_kem.ML_KEM.key_derive` | دالة |
| `كيبير_بي_مل_كيم_مل_كيم_ML_KEM_ينكابس` | `kyber_py.ml_kem.ml_kem.ML_KEM.encaps` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس` | `kyber_py.modules.modules_generic.GenericMatrix` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_بدّل` | `kyber_py.modules.modules_generic.GenericMatrix.transpose` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_بدّل_سيلف` | `kyber_py.modules.modules_generic.GenericMatrix.transpose_self` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_دوت` | `kyber_py.modules.modules_generic.GenericMatrix.dot` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_ديم` | `kyber_py.modules.modules_generic.GenericMatrix.dim` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_ريدوك_كويفيسينتس` | `kyber_py.modules.modules_generic.GenericMatrix.reduce_coefficients` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_مودول` | `kyber_py.modules.modules_generic.GenericModule` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_مودول_عشوائي_يليمينت` | `kyber_py.modules.modules_generic.GenericModule.random_element` | دالة |
| `كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_مودول_فيكتور` | `kyber_py.modules.modules_generic.GenericModule.vector` | دالة |
| `كيبير_بي_مودوليس_مودوليس_فيكتور` | `kyber_py.modules.modules.Vector` | دالة |
| `كيبير_بي_مودوليس_مودوليس_ماتريكس` | `kyber_py.modules.modules.Matrix` | دالة |
| `كيبير_بي_مودوليس_مودوليس_ماتريكس_إلى_نت` | `kyber_py.modules.modules.Matrix.to_ntt` | دالة |
| `كيبير_بي_مودوليس_مودوليس_ماتريكس_ديكومبريس` | `kyber_py.modules.modules.Matrix.decompress` | دالة |
| `كيبير_بي_مودوليس_مودوليس_ماتريكس_فروم_نت` | `kyber_py.modules.modules.Matrix.from_ntt` | دالة |
| `كيبير_بي_مودوليس_مودوليس_ماتريكس_كومبريس` | `kyber_py.modules.modules.Matrix.compress` | دالة |
| `كيبير_بي_مودوليس_مودوليس_ماتريكس_ينكود` | `kyber_py.modules.modules.Matrix.encode` | دالة |
| `كيبير_بي_مودوليس_مودوليس_مودول` | `kyber_py.modules.modules.Module` | دالة |
| `كيبير_بي_مودوليس_مودوليس_مودول_ديكود_فيكتور` | `kyber_py.modules.modules.Module.decode_vector` | دالة |
| `كيبير_بي_مودوليس_مودوليس_مودول_فيكتور` | `kyber_py.modules.modules.Module.vector` | دالة |
| `كيبير_بي_وتيليتيس_وتيلس_بيت_عدد` | `kyber_py.utilities.utils.bit_count` | دالة |
| `كيبير_بي_وتيليتيس_وتيلس_سيليكت_بايتات` | `kyber_py.utilities.utils.select_bytes` | دالة |
| `كيبير_بي_وتيليتيس_وتيلس_كسور_بايتات` | `kyber_py.utilities.utils.xor_bytes` | دالة |
