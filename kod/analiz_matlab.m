% analiz_matlab.m — Python analizinin (analiz.py + analiz_temas.py) MATLAB karşılığı, ders notlarındaki tf/step üslubuyla.
% DURUM: TEST EDİLMEDİ. 1. bölüm 4 Ara, 2. bölüm (temas/empedans) 5 Ara 2026'da yazıldı; Mac mini'de MATLAB kurulu değil.
% Yalnız DOĞRUSAL kısımlar burada: gözlemci, eşik mantığı, anahtarlama ve doyma Python benzetimindedir (kod/temas.py).
% İlk çalıştırmada sonuçlar cikti/sonuclar.json ile karşılaştırılmalı (beklenen değerler aşağıda yorumda).
% Gerekli: Control System Toolbox (tf, step, feedback, rlocus, stepinfo).

clear; clc;
% ---- Motor (CTMS "DC Motor Position: System Modeling", gerçek motordan ölçülmüş) ----
Jm = 3.2284e-6; b = 3.5077e-6; K = 0.0274; R = 4; L = 2.75e-6;
% ---- Varsayımlar (bizim seçimimiz) ----
N = 50; m_kol = 0.10; l_kol = 0.20; Vmax = 12;
J_kol = m_kol*l_kol^2/3;
Jeq   = Jm + J_kol/N^2;

s = tf('s');
G = (K/N) / (s*((Jeq*s + b)*(L*s + R) + K^2));     % Theta_kol / Va
disp('Açık çevrim kutupları:'); disp(pole(G));     % beklenen: 0, -50.83, -1.4545e6

% ---- Routh (yalnız P): a3 s^3 + a2 s^2 + a1 s + (K/N)Kp = 0 ----
a3 = Jeq*L; a2 = Jeq*R + b*L; a1 = b*R + K^2;
Kp_kritik = a2*a1/(a3*K/N)                          % beklenen ≈ 2.03e6

figure; rlocus(G); title('Kök-yer (P denetleyici)');

% ---- PID: kutup yerleştirme (indirgenmiş model a/(s(s+pm)), wn=30, zeta=0.8, alfa=1) ----
a  = (K/N)/(R*Jeq);  pm = (R*b + K^2)/(R*Jeq);
wn = 30; zeta = 0.8; alfa = 1;
Kd = (2*zeta*wn + alfa*wn - pm)/a                   % beklenen ≈ 0.746
Kp = (wn^2 + 2*zeta*alfa*wn^2)/a                    % beklenen ≈ 64.25
Ki = (alfa*wn^3)/a                                  % beklenen ≈ 741.4

% beta = 1 (klasik) ve beta = 0 (I-PD), türev ölçümden
for beta = [1 0]
    Cr = beta*Kp + Ki/s;
    Cy = Kp + Ki/s + Kd*s;
    T  = minreal(G*Cr/(1 + G*Cy));
    bilgi = stepinfo(T, 'SettlingTimeThreshold', 0.02);
    fprintf('beta=%g: asim=%%%.1f, yerlesme=%.3f s\n', beta, bilgi.Overshoot, bilgi.SettlingTime);
    % beklenen: beta=1 → aşım ≈ %30.3, yerleşme ≈ 0.223 s;  beta=0 → aşım ≈ %0.3, yerleşme ≈ 0.187 s
    figure; step(T, 1); grid on; title(sprintf('Kapalı çevrim basamak, beta = %g', beta));
end

%% ================================================================
%% 2. BÖLÜM — Temas modu (empedans), doğrusal analiz. TEST EDİLMEDİ (5 Ara 2026).
%% Beklenen değerler cikti/sonuclar_temas.json'dan (Python, python-control 0.10.2).
%% ================================================================
% Kol miline indirgenmiş büyüklükler
J_a   = Jeq*N^2;                 % beklenen ≈ 0.0094043 kg m^2
b_a   = b*N^2;                   % ≈ 0.00877
b_emk = K^2*N^2/R;               % zıt EMK sönümü ≈ 0.4692 (gerilim → moment dönüşümünde fiziksel kalır)
% Duvar ve empedans (varsayılanlar, kod/temas.py)
k_e = 300; b_e = 0.5;            % duvar: N·m/rad, N·m·s/rad (uçta k_e/l^2 = 7.5 kN/m)
K_d = 5;   B_d = 1.0;            % sanal yay ve sönüm
Ts  = 1e-3; T = 1.5*Ts;          % örnekleme + 1 örnek hesap gecikmesi → etkin gecikme ≈ 1.5 Ts
b_t = b_a + b_emk + b_e;         % ≈ 0.97799

% Temasta kapalı çevrim (δ = θ − θ_w):  J_a δ'' + b_t δ' + k_e δ = (K_d(δ_eq − δ) − B_d δ') e^{−sT}
D   = (1 - s*T/2)/(1 + s*T/2);   % 1. derece Padé
Pl  = 1/(J_a*s^2 + b_t*s + k_e);
Td  = minreal(K_d*D*Pl/(1 + (K_d + B_d*s)*D*Pl));   % δ_eq → δ
Ttau = minreal((k_e + b_e*s)*Td);                    % δ_eq → τ_e
disp('Temas modu kutupları (Padé):'); disp(pole(Td));
% beklenen: −1079.2, −125.90 ± 155.62j
disp('DC kazancı τ_e/δ_eq [N·m/rad]:'); disp(dcgain(Ttau));
% beklenen: K_d k_e/(K_d + k_e) = 4.918

% Routh (karakteristik polinom a3 s^3 + a2 s^2 + a1 s + a0)
a3 = J_a*T/2; a2 = J_a + (b_t - B_d)*T/2; a1 = b_t + B_d + (k_e - K_d)*T/2; a0 = k_e + K_d;
Kd_max = (a2*(b_t + B_d + k_e*T/2) - a3*k_e)/(a2*T/2 + a3)   % beklenen ≈ 1317 (B_d = 1)
Bd_max = b_t + 2*J_a/T                                        % beklenen ≈ 13.52 (a2 > 0)
Bd3 = 3; a2_3 = J_a + (b_t - Bd3)*T/2;
ke_max_Bd3 = (a2_3*(b_t + Bd3 - K_d*T/2) - a3*K_d)/((Bd3 - b_t)*T^2/4)  % beklenen ≈ 2.753e4

% Kök-yer: K_d'ye göre  (karakteristik = (J_a s^2 + b_t s + k_e)(1+sT/2) + B_d s(1−sT/2) + K_d(1−sT/2))
L_Kd = (1 - s*T/2)/((J_a*s^2 + b_t*s + k_e)*(1 + s*T/2) + B_d*s*(1 - s*T/2));
figure; rlocus(L_Kd); title('Kök-yer: K_d (temas modu, Padé)');
% k_e'ye göre (B_d = 3 ile sağ yarı düzleme geçiş görülür)
L_ke = (1 + s*T/2)/((J_a*s^2 + b_t*s)*(1 + s*T/2) + (K_d + Bd3*s)*(1 - s*T/2));
figure; rlocus(L_ke); title('Kök-yer: k_e (temas modu, B_d = 3, Padé)');

% Parametre aileleri: θ_eq'ya 1° basamak → temas momenti
figure; hold on;
for Kd_i = [2 5 10 20]
    Tt = minreal((k_e + b_e*s)*Kd_i*D*Pl/(1 + (Kd_i + B_d*s)*D*Pl));
    step(Tt*pi/180, 0.25);
end
legend('K_d=2','K_d=5','K_d=10','K_d=20'); title('τ_e, θ_eq''ya 1° basamak'); grid on;
% beklenen kalıcı değerler (N·m/°): 0.0347, 0.0858, 0.1689, 0.3272 (B_d = 1 ile değişmez: yalnız K_d, k_e'ye bağlı)

% Ayrık kesin model (ZOH + 1 örnek gecikme), kararlılık: max|eig| < 1
Ac = [0 1; -k_e/J_a -b_t/J_a]; Bc = [0; 1/J_a];
sysd = c2d(ss(Ac, Bc, eye(2), 0), Ts, 'zoh');
Ad = [sysd.A sysd.B; -[K_d B_d] 0];
rho = max(abs(eig(Ad)))          % beklenen ≈ 0.8817 (B_d = 1)
