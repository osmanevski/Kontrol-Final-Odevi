% analiz_matlab.m — Python analizinin (analiz.py) MATLAB karşılığı, ders notlarındaki tf/step üslubuyla.
% DURUM: TEST EDİLMEDİ. 4 Ara 2026'da yazıldı; Mac mini'de MATLAB kurulu değil.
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
