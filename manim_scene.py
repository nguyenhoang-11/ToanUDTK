# -*- coding: utf-8 -*-
from manim import *
import numpy as np

FONT      = "Arial"
C_TITLE   = "#58C4DD"
C_ACCENT  = "#FFD700"
C_OK      = "#83C167"
C_HIGH    = "#FF6B6B"
C_NEUTRAL = "#DDDDDD"
C_BG      = "#1C1C2E"
C_PURPLE  = "#C084FC"


def tv(text, size=32, color=WHITE, **kw):
    return Text(text, font=FONT, font_size=size, color=color, **kw)


def make_matrix_mob(data, color=C_NEUTRAL, elem_size=26):
    arr = np.array(data, dtype=float)
    m, n = arr.shape
    entries = []
    for row in arr:
        for val in row:
            v = round(float(val), 4)
            s = str(int(v)) if v == int(v) else f"{v:.2f}"
            entries.append(s)
    return Matrix(
        [[entries[i * n + j] for j in range(n)] for i in range(m)],
        element_to_mobject_config={"font_size": elem_size, "color": color},
        bracket_h_buff=0.15, bracket_v_buff=0.1,
    )


def sec_title(text):
    return tv(text, size=36, color=C_TITLE).to_edge(UP, buff=0.3)


def highlight_row(mat, row_idx, n_cols, color=C_HIGH):
    """Tra ve VGroup cac SurroundingRectangle bao quanh hang row_idx."""
    return VGroup(*[
        SurroundingRectangle(mat.get_entries()[row_idx * n_cols + j],
                             color=color, buff=0.06)
        for j in range(n_cols)
    ])


def highlight_entry(mat, row, col, n_cols, color=C_ACCENT):
    return SurroundingRectangle(
        mat.get_entries()[row * n_cols + col], color=color, buff=0.06
    )


# =============================================================
#  CANH 1 — GIOI THIEU  (~40 giay)
# =============================================================
class Scene1_GioiThieu(Scene):
    def construct(self):
        self.camera.background_color = C_BG

        title  = tv("Phan Ra Ma Tran", size=52, color=C_TITLE)
        sub    = tv("LU  va  QR  Decomposition", size=34, color=C_ACCENT)
        line   = Line(LEFT * 5.5, RIGHT * 5.5, color=C_ACCENT, stroke_width=1.5)
        header = VGroup(title, sub, line).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.6)

        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub), Create(line), run_time=0.8)
        self.wait(0.5)

        b1 = tv("Phan ra LU :  PA = LU",       size=28)
        b2 = tv("Phan ra QR :  A = QR",         size=28)
        b3 = tv("Ung dung   :  Giai he Ax = b", size=28)
        bullets = VGroup(b1, b2, b3).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        bullets.next_to(line, DOWN, buff=0.7)

        for b in bullets:
            self.play(FadeIn(b, shift=RIGHT * 0.4), run_time=0.7)
            self.wait(0.8)

        self.wait(1.0)
        self.play(FadeOut(VGroup(header, bullets)), run_time=0.6)


# =============================================================
#  CANH 2 — PHAN RA LU  (~2 phut 30 giay)
# =============================================================
class Scene2_LU(Scene):
    def construct(self):
        self.camera.background_color = C_BG
        sec = sec_title("Phan 1: Phan Ra LU")
        self.play(Write(sec), run_time=1.1)

        # Layout 3 cot can bang:
        #   COT TRAI  x=-4.2: ma tran U
        #   COT GIUA  x= 0.0: khung ghi chu
        #   COT PHAI  x=+4.2: ma tran P/L
        MAT_CENTER  = LEFT  * 4.5 + DOWN * 0.3
        INFO_CENTER = ORIGIN        + DOWN * 0.2
        MAT2_CENTER = RIGHT * 4.5  + DOWN * 0.3

        A_data = [[2, 1, 1], [4, 3, 3], [8, 7, 9]]
        P_data = [[0, 0, 1], [0, 1, 0], [1, 0, 0]]
        L_f    = [[1, 0, 0], [0.5, 1, 0], [0.25, 1.5, 1]]
        U_f    = [[8, 7, 9], [0, -0.5, -1.5], [0, 0, 1.0]]

        # ---- 2a. Gioi thieu ----
        q_line = tv("Bai toan: Tim P, L, U  sao cho  PA = LU", size=26, color=C_ACCENT)
        q_line.next_to(sec, DOWN, buff=0.45)
        d1 = tv("P : ma tran hoan vi  (chon pivot on dinh)", size=22, color=C_NEUTRAL)
        d2 = tv("L : ma tran tam giac duoi  (duong cheo = 1)", size=22, color=C_NEUTRAL)
        d3 = tv("U : ma tran tam giac tren", size=22, color=C_NEUTRAL)
        defs = VGroup(d1, d2, d3).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        defs.next_to(q_line, DOWN, buff=0.38)

        lbl_A0 = tv("A =", size=24)
        mat_A0 = make_matrix_mob(A_data)
        grp_A0 = VGroup(lbl_A0, mat_A0).arrange(RIGHT, buff=0.2)
        grp_A0.next_to(defs, DOWN, buff=0.5)
        grp_A0.set_x(0)  # can giua theo chieu ngang

        self.play(FadeIn(q_line), run_time=0.9); self.wait(0.7)
        for d in defs:
            self.play(FadeIn(d), run_time=0.8); self.wait(0.7)
        self.play(FadeIn(grp_A0), run_time=1.0); self.wait(1.2)
        self.play(FadeOut(VGroup(q_line, defs, grp_A0)), run_time=0.8)

        def make_info_box(items, box_color=C_ACCENT, width=4.8, item_buff=0.26):
            content = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=item_buff)
            content.move_to(INFO_CENTER)
            box = RoundedRectangle(
                width=width, height=content.height + 0.55,
                corner_radius=0.15, color=box_color, stroke_width=1.5
            ).move_to(content)
            return VGroup(box, content)

        # ---- 2b. Buoc 1: Partial Pivoting ----
        step = tv("Buoc 1: Partial Pivoting — Chon hang pivot", size=26, color=C_ACCENT)
        step.next_to(sec, DOWN, buff=0.35)
        self.play(Write(step), run_time=1.0); self.wait(0.7)

        mat_work = make_matrix_mob(A_data, elem_size=24).move_to(MAT_CENTER)
        lbl_w = tv("A =", size=22).next_to(mat_work, UP, buff=0.15)
        self.play(FadeIn(lbl_w), Write(mat_work), run_time=1.2); self.wait(0.8)

        e1 = tv("1. Xet cot 1:  |2|, |4|, |8|",     size=21, color=C_HIGH)
        e2 = tv("2. Max = |8| → hang 3 lam pivot",   size=21, color=C_OK)
        e3 = tv("3. Hoan vi hang 1 <-> hang 3",       size=21, color=C_ACCENT)
        e4 = tv("4. Ghi phep hoan vi vao ma tran P",  size=21, color=C_NEUTRAL)
        box1 = make_info_box([e1, e2, e3, e4])
        self.play(FadeIn(box1), run_time=1.0); self.wait(0.8)

        col1_hi = VGroup(*[SurroundingRectangle(mat_work.get_entries()[i*3], color=C_HIGH, buff=0.06) for i in range(3)])
        self.play(Create(col1_hi), run_time=0.8); self.wait(0.9)
        row3_hi = highlight_row(mat_work, 2, 3, color=C_OK)
        self.play(FadeOut(col1_hi), Create(row3_hi), run_time=0.8); self.wait(0.9)
        self.play(FadeOut(row3_hi))

        A_sw = [[8, 7, 9], [4, 3, 3], [2, 1, 1]]
        mat_sw = make_matrix_mob(A_sw, elem_size=24).move_to(MAT_CENTER)
        lbl_sw = tv("A (sau hoan vi) =", size=19, color=C_NEUTRAL).next_to(mat_sw, UP, buff=0.15)
        self.play(Transform(mat_work, mat_sw), ReplacementTransform(lbl_w, lbl_sw), run_time=1.2)
        self.wait(0.8)

        mat_P0 = make_matrix_mob(P_data, color=C_NEUTRAL, elem_size=20).move_to(MAT2_CENTER)
        lbl_P0 = tv("Ma tran P:", size=19, color=C_NEUTRAL).next_to(mat_P0, UP, buff=0.12)
        grp_P = VGroup(lbl_P0, mat_P0)
        self.play(FadeIn(grp_P), run_time=1.0); self.wait(1.2)
        self.play(FadeOut(VGroup(step, lbl_sw, box1, grp_P)), run_time=0.8)

        # ---- 2c. Buoc 2: Khu cot 1 ----
        step2 = tv("Buoc 2: Khu cot 1 — Tinh nhan tu", size=26, color=C_ACCENT)
        step2.next_to(sec, DOWN, buff=0.35)
        self.play(Write(step2), run_time=1.0); self.wait(0.7)

        lbl_mat2 = tv("U (dang xu ly) =", size=19, color=C_NEUTRAL).next_to(mat_work, UP, buff=0.15)
        self.play(FadeIn(lbl_mat2), run_time=0.7)

        formula_l = MathTex(r"\ell_{ik} = \frac{U_{ik}}{U_{kk}}", font_size=30, color=C_NEUTRAL)
        piv_lbl   = tv("Pivot U[1,1] = 8", size=20, color=C_ACCENT)
        l21_eq    = MathTex(r"\ell_{21} = 4/8 = 0.5",   font_size=27, color=C_HIGH)
        l31_eq    = MathTex(r"\ell_{31} = 2/8 = 0.25",  font_size=27, color=C_PURPLE)
        note_L    = tv("Ghi l21, l31 vao cot 1 cua L", size=20, color=C_OK)
        box2 = make_info_box([formula_l, piv_lbl, l21_eq, l31_eq, note_L], item_buff=0.22)

        piv_hi = highlight_entry(mat_work, 0, 0, 3, color=C_ACCENT)
        self.play(Write(box2), Create(piv_hi), run_time=1.0); self.wait(0.9)
        hi21 = highlight_entry(mat_work, 1, 0, 3, color=C_HIGH)
        hi31 = highlight_entry(mat_work, 2, 0, 3, color=C_PURPLE)
        self.play(Create(hi21), Create(hi31), run_time=0.9); self.wait(1.2)
        self.play(FadeOut(VGroup(piv_hi, hi21, hi31)))

        U1_data = [[8, 7, 9], [0, -0.5, -1.5], [0, -0.75, -1.25]]
        mat_U1 = make_matrix_mob(U1_data, elem_size=24).move_to(MAT_CENTER)
        lbl_U1 = tv("U (sau khu cot 1) =", size=19, color=C_OK).next_to(mat_U1, UP, buff=0.15)
        z_hi = VGroup(highlight_entry(mat_U1,1,0,3,C_OK), highlight_entry(mat_U1,2,0,3,C_OK))
        self.play(Transform(mat_work, mat_U1), ReplacementTransform(lbl_mat2, lbl_U1), run_time=1.0)
        self.play(Create(z_hi), run_time=0.7); self.wait(0.9)

        L_p = [[1,0,0],[0.5,1,0],[0.25,0,1]]
        mat_L = make_matrix_mob(L_p, color=C_OK, elem_size=20).move_to(MAT2_CENTER)
        lbl_L = tv("L (sau buoc 2):", size=19, color=C_OK).next_to(mat_L, UP, buff=0.12)
        grp_L = VGroup(lbl_L, mat_L)
        self.play(FadeIn(grp_L), run_time=1.1); self.wait(1.2)
        self.play(FadeOut(VGroup(step2, box2, z_hi, lbl_U1, grp_L)), run_time=0.8)

        # ---- 2d. Buoc 3: Khu cot 2 ----
        step3 = tv("Buoc 3: Khu cot 2 — Cap nhat U va L", size=26, color=C_ACCENT)
        step3.next_to(sec, DOWN, buff=0.35)
        self.play(Write(step3), run_time=1.0); self.wait(0.7)

        lbl_mat3 = tv("U (dang xu ly) =", size=19, color=C_NEUTRAL).next_to(mat_work, UP, buff=0.15)
        self.play(FadeIn(lbl_mat3), run_time=0.7)

        piv2_lbl = tv("Pivot U[2,2] = -0.5", size=20, color=C_ACCENT)
        l32_eq   = MathTex(r"\ell_{32} = \frac{-0.75}{-0.5} = 1.5", font_size=27, color=C_HIGH)
        note_L2  = tv("Ghi l32 vao cot 2 cua L", size=20, color=C_OK)
        box3 = make_info_box([piv2_lbl, l32_eq, note_L2], item_buff=0.28)

        piv2_hi = highlight_entry(mat_work, 1, 1, 3, color=C_ACCENT)
        hi32    = highlight_entry(mat_work, 2, 1, 3, color=C_HIGH)
        self.play(Create(piv2_hi), Write(box3), run_time=1.2); self.wait(0.9)
        self.play(Create(hi32), run_time=0.7); self.wait(1.0)
        self.play(FadeOut(VGroup(piv2_hi, hi32)))

        U_f = [[8, 7, 9], [0, -0.5, -1.5], [0, 0, 1.0]]
        mat_Uf = make_matrix_mob(U_f, elem_size=24).move_to(MAT_CENTER)
        lbl_Uf = tv("U (hoan chinh) =", size=19, color=C_OK).next_to(mat_Uf, UP, buff=0.15)
        z2_hi  = highlight_entry(mat_Uf, 2, 1, 3, color=C_OK)
        self.play(Transform(mat_work, mat_Uf), ReplacementTransform(lbl_mat3, lbl_Uf), run_time=1.0)
        self.play(Create(z2_hi), run_time=0.7); self.wait(0.9)

        L_f2 = [[1,0,0],[0.5,1,0],[0.25,1.5,1]]
        mat_L2 = make_matrix_mob(L_f2, color=C_OK, elem_size=20).move_to(MAT2_CENTER)
        lbl_L2 = tv("L (hoan chinh):", size=19, color=C_OK).next_to(mat_L2, UP, buff=0.12)
        grp_L2 = VGroup(lbl_L2, mat_L2)
        self.play(FadeIn(grp_L2), run_time=1.1); self.wait(1.2)
        self.play(FadeOut(VGroup(step3, box3, z2_hi, lbl_Uf, grp_L2, mat_work)), run_time=0.8)

        # ---- 2e. Ket qua P, L, U ----
        step4 = tv("Ket qua:  PA = LU", size=28, color=C_OK).next_to(sec, DOWN, buff=0.38)
        self.play(Write(step4), run_time=1.0)

        def lmat(label, data, col=C_NEUTRAL):
            m = make_matrix_mob(data, color=col)
            l = tv(label + " =", size=22)
            return VGroup(l, m).arrange(RIGHT, buff=0.12).scale(0.85)

        trio = VGroup(
            lmat("P", P_data, C_NEUTRAL),
            lmat("L", L_f,    C_OK),
            lmat("U", U_f,    C_ACCENT),
        ).arrange(RIGHT, buff=0.5).next_to(step4, DOWN, buff=0.5)

        self.play(FadeIn(trio[0]), run_time=0.9); self.wait(0.8)
        self.play(FadeIn(trio[1]), run_time=0.9); self.wait(0.8)
        self.play(FadeIn(trio[2]), run_time=0.9); self.wait(1.0)

        check = tv("Kiem chung:  L x U = PA   [PASS]", size=24, color=C_OK)
        check.next_to(trio, DOWN, buff=0.45)
        self.play(FadeIn(check), run_time=1.0); self.wait(1.0)

        # ---- 2f. Giai Ax = b ----
        self.play(FadeOut(VGroup(step4, trio, check)), run_time=0.8)

        step5 = tv("Ung dung: Giai  Ax = b  dung LU", size=26, color=C_ACCENT)
        step5.next_to(sec, DOWN, buff=0.38)
        self.play(Write(step5), run_time=1.0); self.wait(0.7)

        idea  = tv("PA = LU  →  Giai Ly = Pb,  roi Ux = y", size=24, color=C_NEUTRAL).next_to(step5, DOWN, buff=0.4)
        b_lbl = tv("Cho b = [1,  2,  4]", size=24).next_to(idea, DOWN, buff=0.4)
        self.play(FadeIn(idea), run_time=0.9); self.wait(0.7)
        self.play(FadeIn(b_lbl), run_time=0.8); self.wait(0.8)

        s1 = VGroup(tv("Buoc 1:  Giai Ly = Pb  (the xuoi):", size=23, color=C_NEUTRAL),
                    tv("y = [4,   0,   0]", size=23, color=C_OK)).arrange(RIGHT, buff=0.3)
        s1.next_to(b_lbl, DOWN, buff=0.45)
        self.play(FadeIn(s1[0]), run_time=0.9); self.wait(0.7)
        self.play(FadeIn(s1[1]), run_time=0.9); self.wait(1.0)

        s2 = VGroup(tv("Buoc 2:  Giai Ux = y  (the nguoc):", size=23, color=C_NEUTRAL),
                    tv("x = [0.5,   0,   0]", size=23, color=C_OK)).arrange(RIGHT, buff=0.3)
        s2.next_to(s1, DOWN, buff=0.45)
        self.play(FadeIn(s2[0]), run_time=0.9); self.wait(0.7)
        self.play(FadeIn(s2[1]), run_time=0.9); self.wait(1.2)

        adv = tv("Uu diem: Phan ra 1 lan, giai nhieu b chi ton O(n^2)",
                 size=22, color=C_ACCENT).next_to(s2, DOWN, buff=0.45)
        self.play(FadeIn(adv), run_time=1.0); self.wait(1.0)

        self.play(FadeOut(VGroup(sec, step5, idea, b_lbl, s1, s2, adv)), run_time=0.9)


# =============================================================
#  CANH 3 — PHAN RA QR  (~2 phut)
# =============================================================
class Scene3_QR(Scene):
    def construct(self):
        self.camera.background_color = C_BG
        sec = sec_title("Phan 2: Phan Ra QR")
        self.play(Write(sec), run_time=1.1)

        # ---- 3a. Gioi thieu ----
        intro_lines = VGroup(
            tv("Bai toan: Phan tich  A = QR", size=26, color=C_ACCENT),
            tv("Q : ma tran truc chuan  ( Q^T Q = I )", size=24, color=C_NEUTRAL),
            tv("R : ma tran tam giac tren (duong cheo > 0)", size=24, color=C_NEUTRAL),
            tv("Phuong phap: Modified Gram-Schmidt (MGS)", size=24, color=C_NEUTRAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).next_to(sec, DOWN, buff=0.45)

        for line in intro_lines:
            self.play(FadeIn(line), run_time=0.9)
            self.wait(0.45)
        self.wait(0.7)
        self.play(FadeOut(intro_lines), run_time=0.8)

        # ---- 3b. Y tuong Gram-Schmidt 2D ----
        step1 = tv("Y tuong MGS: Truc giao hoa tung buoc (minh hoa 2D)",
                   size=24, color=C_ACCENT).next_to(sec, DOWN, buff=0.38)
        self.play(Write(step1), run_time=1.0)
        self.wait(0.7)

        axes = Axes(
            x_range=[-0.3, 4.5, 1], y_range=[-0.3, 3.8, 1],
            x_length=4.5, y_length=3.8,
            axis_config={"color": GREY, "stroke_width": 1.5, "tip_length": 0.15},
        ).shift(LEFT * 3.0 + DOWN * 0.7)
        xl = tv("x", size=18, color=GREY).next_to(axes.x_axis.get_end(), RIGHT, buff=0.1)
        yl = tv("y", size=18, color=GREY).next_to(axes.y_axis.get_end(), UP, buff=0.1)
        self.play(Create(axes), FadeIn(xl), FadeIn(yl), run_time=1.1)

        O  = axes.c2p(0, 0)
        A1 = axes.c2p(3, 1)
        A2 = axes.c2p(1, 3)

        va1 = Arrow(O, A1, buff=0, color=C_HIGH,   stroke_width=3.5)
        va2 = Arrow(O, A2, buff=0, color=C_ACCENT, stroke_width=3.5)
        la1 = tv("a1=(3,1)", size=19, color=C_HIGH).next_to(va1.get_end(), RIGHT, buff=0.1)
        la2 = tv("a2=(1,3)", size=19, color=C_ACCENT).next_to(va2.get_end(), UP, buff=0.1)
        self.play(GrowArrow(va1), FadeIn(la1), run_time=1.1)
        self.wait(0.8)
        self.play(GrowArrow(va2), FadeIn(la2), run_time=1.1)
        self.wait(0.9)

        # Ghi chu ben phai
        NX = RIGHT * 1.5  # offset goc trai cua panel ghi chu

        n1 = tv("B1: Chuan hoa a1", size=22, color=C_OK).shift(NX + UP * 1.8)
        n1b = tv("q1 = a1 / ||a1||", size=21, color=C_NEUTRAL).next_to(n1, DOWN, buff=0.18)
        self.play(FadeIn(n1), run_time=0.8); self.wait(0.2)
        self.play(FadeIn(n1b), run_time=0.7)

        a1_np = np.array([3.0, 1.0])
        q1_np = a1_np / np.linalg.norm(a1_np)
        vq1 = Arrow(O, axes.c2p(*q1_np), buff=0, color=C_OK, stroke_width=3.5)
        lq1 = tv("q1", size=20, color=C_OK).next_to(vq1.get_end(), DOWN+RIGHT, buff=0.05)
        self.play(GrowArrow(vq1), FadeIn(lq1), run_time=1.2)
        self.wait(0.7)

        n2 = tv("B2: Chieu a2 len q1", size=22, color=C_OK).next_to(n1b, DOWN, buff=0.35)
        n2b = tv("proj = (a2.q1) * q1", size=21, color=C_NEUTRAL).next_to(n2, DOWN, buff=0.18)
        self.play(FadeIn(n2), run_time=0.8); self.wait(0.2)
        self.play(FadeIn(n2b), run_time=0.7)

        a2_np = np.array([1.0, 3.0])
        proj_s = float(np.dot(a2_np, q1_np))
        proj_np = q1_np * proj_s
        PROJ = axes.c2p(*proj_np)

        # Ve duong chieu vuong goc
        perp_line = DashedLine(A2, PROJ, color=GREY, stroke_width=2)
        proj_vec  = Arrow(O, PROJ, buff=0, color=YELLOW, stroke_width=3)
        l_proj    = tv("proj", size=18, color=YELLOW).next_to(proj_vec.get_end(), RIGHT+DOWN, buff=0.05)
        self.play(Create(perp_line), run_time=0.9)
        self.play(GrowArrow(proj_vec), FadeIn(l_proj), run_time=1.0)
        self.wait(1.0)

        n3 = tv("B3: Tru chieu  →  v2", size=22, color=C_OK).next_to(n2b, DOWN, buff=0.35)
        n3b = tv("v2 = a2 - proj", size=21, color=C_NEUTRAL).next_to(n3, DOWN, buff=0.18)
        self.play(FadeIn(n3), run_time=0.8); self.wait(0.2)
        self.play(FadeIn(n3b), run_time=0.7)

        v2_np = a2_np - proj_np
        vv2 = Arrow(O, axes.c2p(*v2_np), buff=0, color=C_PURPLE, stroke_width=3.5)
        lv2 = tv("v2", size=20, color=C_PURPLE).next_to(vv2.get_end(), LEFT, buff=0.1)
        self.play(GrowArrow(vv2), FadeIn(lv2), run_time=1.2)
        self.wait(1.0)

        n4 = tv("B4: Chuan hoa v2  →  q2", size=22, color=C_OK).next_to(n3b, DOWN, buff=0.35)
        self.play(FadeIn(n4), run_time=0.8)

        q2_np = v2_np / np.linalg.norm(v2_np)
        vq2 = Arrow(O, axes.c2p(*q2_np), buff=0, color=C_OK, stroke_width=3.5)
        lq2 = tv("q2", size=20, color=C_OK).next_to(vq2.get_end(), LEFT, buff=0.1)
        self.play(GrowArrow(vq2), FadeIn(lq2), run_time=1.2)
        self.wait(0.9)

        # Goc vuong goc
        angle_mark = RightAngle(vq1, vq2, length=0.18, color=C_OK)
        ok_txt = tv("q1 _|_ q2", size=22, color=C_OK).shift(NX + DOWN * 2.6)
        self.play(Create(angle_mark), FadeIn(ok_txt), run_time=1.0)
        self.wait(1.0)

        self.play(FadeOut(VGroup(
            axes, xl, yl, va1, va2, la1, la2,
            vq1, lq1, vq2, lq2,
            proj_vec, l_proj, perp_line, vv2, lv2,
            angle_mark, ok_txt,
            n1, n1b, n2, n2b, n3, n3b, n4, step1
        )), run_time=0.9)

        # ---- 3c. Ap dung 3x3 ----
        step2 = tv("Ap dung MGS voi ma tran A (3x3)", size=26, color=C_ACCENT)
        step2.next_to(sec, DOWN, buff=0.38)
        self.play(Write(step2), run_time=1.0)
        self.wait(0.7)

        A_data = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
        Q_data = [[ 0.71,  0.41, -0.58],
                  [ 0.71, -0.41,  0.58],
                  [ 0.00,  0.82,  0.58]]
        R_data = [[1.41, 0.71, 0.71],
                  [0.00, 1.22, 0.41],
                  [0.00, 0.00, 1.15]]

        lbl_A = tv("A =", size=24); mat_A = make_matrix_mob(A_data)
        lbl_Q = tv("Q =", size=24); mat_Q = make_matrix_mob(Q_data, color=C_OK)
        lbl_R = tv("R =", size=24); mat_R = make_matrix_mob(R_data, color=C_ACCENT)

        grp_A = VGroup(lbl_A, mat_A).arrange(RIGHT, buff=0.15)
        grp_Q = VGroup(lbl_Q, mat_Q).arrange(RIGHT, buff=0.15)
        grp_R = VGroup(lbl_R, mat_R).arrange(RIGHT, buff=0.15)
        row   = VGroup(grp_A, grp_Q, grp_R).arrange(RIGHT, buff=0.55).scale(0.87)
        row.next_to(step2, DOWN, buff=0.5)

        self.play(FadeIn(grp_A), run_time=1.0)
        self.wait(0.8)

        arrow_aqr = Arrow(grp_A.get_right(), grp_Q.get_left(), buff=0.05,
                          color=WHITE, stroke_width=2, max_tip_length_to_length_ratio=0.2)
        self.play(GrowArrow(arrow_aqr), run_time=0.8)
        self.play(FadeIn(grp_Q), run_time=1.1); self.wait(0.8)
        self.play(FadeIn(grp_R), run_time=1.1); self.wait(1.0)

        # Giai thich cot Q
        q_note = tv("Cac cot Q truc giao nhau va co do dai = 1",
                    size=22, color=C_NEUTRAL).next_to(row, DOWN, buff=0.4)
        self.play(FadeIn(q_note), run_time=0.9); self.wait(0.9)

        # Giai thich cau truc R
        r_note = tv("R chua cac he so chieu  (R_{jk} = q_j . a_k)",
                    size=22, color=C_NEUTRAL).next_to(q_note, DOWN, buff=0.3)
        self.play(FadeIn(r_note), run_time=0.9); self.wait(0.9)

        c1 = tv("Q^T Q = I   [OK]", size=24, color=C_OK)
        c2 = tv("Q x R = A   [OK]", size=24, color=C_OK)
        checks = VGroup(c1, c2).arrange(RIGHT, buff=1.2).next_to(r_note, DOWN, buff=0.4)
        self.play(FadeIn(c1), run_time=0.8); self.wait(0.7)
        self.play(FadeIn(c2), run_time=0.8); self.wait(1.0)

        self.play(FadeOut(VGroup(sec, step2, row, arrow_aqr,
                                  q_note, r_note, checks)), run_time=0.9)


# =============================================================
#  CANH 4 — CHEO HOA  (~45 giay)
# =============================================================
class Scene4_CheoHoa(Scene):
    def construct(self):
        self.camera.background_color = C_BG
        sec = sec_title("Phan 3: Cheo Hoa Ma Tran")
        self.play(Write(sec), run_time=1.1)

        formula = MathTex(r"A = P\,D\,P^{-1}", font_size=48, color=C_ACCENT)
        formula.next_to(sec, DOWN, buff=0.45)
        self.play(Write(formula), run_time=1.2)
        self.wait(0.8)

        d1 = tv("D : ma tran duong cheo  →  chua tri rieng (eigenvalues)", size=23, color=C_NEUTRAL)
        d2 = tv("P : ma tran cac vector rieng (eigenvectors) theo cot",     size=23, color=C_NEUTRAL)
        descs = VGroup(d1, d2).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(formula, DOWN, buff=0.4)
        for d in descs:
            self.play(FadeIn(d), run_time=0.9); self.wait(0.8)
        self.wait(0.7)

        A_data = [[4, 1], [2, 3]]
        D_data = [[5, 0], [0, 2]]
        P_mat  = [[0.71, -0.45], [0.71,  0.89]]

        grp_A = VGroup(tv("A =", size=24), make_matrix_mob(A_data, elem_size=24)).arrange(RIGHT, buff=0.12)
        grp_D = VGroup(tv("D =", size=24), make_matrix_mob(D_data, color=C_ACCENT, elem_size=24)).arrange(RIGHT, buff=0.12)
        grp_P = VGroup(tv("P =", size=24), make_matrix_mob(P_mat,  color=C_OK,     elem_size=24)).arrange(RIGHT, buff=0.12)
        trio  = VGroup(grp_A, grp_D, grp_P).arrange(RIGHT, buff=0.7).next_to(descs, DOWN, buff=0.45)

        ev = tv("Tri rieng:  lam1 = 5,   lam2 = 2", size=24, color=C_ACCENT).next_to(trio, DOWN, buff=0.35)

        self.play(FadeIn(grp_A), run_time=0.9); self.wait(0.7)
        self.play(FadeIn(ev),    run_time=0.9); self.wait(0.7)
        self.play(FadeIn(grp_D), run_time=1.0); self.wait(0.7)
        self.play(FadeIn(grp_P), run_time=1.0); self.wait(0.9)

        check = tv("Kiem chung:  P D P^(-1) = A   [PASS]", size=23, color=C_OK)
        check.next_to(ev, DOWN, buff=0.35)
        self.play(FadeIn(check), run_time=1.0); self.wait(0.9)

        ak     = MathTex(r"A^k = P\,D^k\,P^{-1}", font_size=36, color=C_ACCENT)
        ak_n1  = tv("D^k : chi luy thua tren duong cheo  →  O(n^2)", size=22, color=C_NEUTRAL)
        ak_n2  = tv("Vi du: A^10 tinh nhanh hon nhieu qua D^10",      size=22, color=C_NEUTRAL)
        ak_grp = VGroup(ak, ak_n1, ak_n2).arrange(DOWN, buff=0.3).next_to(check, DOWN, buff=0.4)

        self.play(Write(ak), run_time=1.0); self.wait(0.7)
        self.play(FadeIn(ak_n1), run_time=0.8); self.wait(0.2)
        self.play(FadeIn(ak_n2), run_time=0.8); self.wait(1.0)

        self.play(FadeOut(VGroup(sec, formula, descs, trio, ev, check, ak_grp)), run_time=0.9)


# =============================================================
#  CANH 5 — TONG KET  (~20 giay)
# =============================================================
class Scene5_TongKet(Scene):
    def construct(self):
        self.camera.background_color = C_BG

        title = tv("Tong Ket", size=42, color=C_TITLE)

        table = Table(
            [
                ["Dieu kien", "A kha nghich",       "Moi ma tran A"],
                ["Chi phi",   "O(n^3)",              "O(mn^2)"],
                ["Uu diem",   "Nhanh, tai su dung",  "On dinh so hoc"],
                ["Ung dung",  "Giai Ax=b nhieu lan", "Least squares"],
            ],
            col_labels=[
                Text("", font=FONT, font_size=22),
                Text("Phan ra LU", font=FONT, font_size=22, color=C_ACCENT),
                Text("Phan ra QR", font=FONT, font_size=22, color=C_ACCENT),
            ],
            element_to_mobject=lambda s: Text(s, font=FONT, font_size=20),
            include_outer_lines=True,
            line_config={"stroke_width": 1, "color": GREY},
            v_buff=0.38,
            h_buff=0.55,
        )
        for row in range(1, 5):
            for col in (2, 3):
                table.get_cell((row, col)).set_color(C_OK)
        table.scale(0.95)

        closing = tv("Phan ra ma tran — nen tang cua tinh toan khoa hoc",
                     size=24, color=C_ACCENT)

        # Sap xep layout truoc khi animate
        VGroup(title, table, closing).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        self.play(Write(title), run_time=0.8)
        self.wait(0.3)
        self.play(Create(table.get_horizontal_lines()),
                  Create(table.get_vertical_lines()), run_time=0.8)
        self.play(FadeIn(table.get_col_labels()), run_time=0.6)
        self.wait(0.3)
        for row_idx in range(1, 5):
            self.play(FadeIn(table.get_rows()[row_idx]), run_time=0.6)
            self.wait(0.6)
        self.wait(0.8)

        self.play(FadeIn(closing), run_time=0.8)
        self.wait(2.0)

        self.play(FadeOut(VGroup(title, table, closing)), run_time=0.7)


# =============================================================
#  FULL VIDEO
# =============================================================
class FullVideo(Scene):
    def construct(self):
        self.camera.background_color = C_BG
        for Cls in [Scene1_GioiThieu, Scene2_LU, Scene3_QR,
                    Scene4_CheoHoa, Scene5_TongKet]:
            Cls.construct(self)
