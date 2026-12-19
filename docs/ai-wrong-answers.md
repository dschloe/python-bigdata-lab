# 인공지능 트랙 오답 목록 (track-ai, 2026-12-19)

문항마다 그럴듯한 오답 1개. 모두 CPython(`ai_tracks.py --wrong`)과 Pyodide 0.27.2에서 ❌(또는 오류)로 떨어짐을 확인했다. 아래는 정답 코드와 달라진 줄.


## 분류 (ml-clf)

| 수업 | 문항 | 오답에서 바뀐 부분 |
|---|---|---|
| c01_first_classifier | 1. X와 y 나누기 | `X = df.drop(columns=["회원ID"])` |
| c01_first_classifier | 2. 학습용·평가용 나누기 | `X, y, test_size=0.25, random_state=42)` |
| c01_first_classifier | 3. 기준선 모델 | `base_acc = round(dummy.score(X_train, y_train), 3)` |
| c01_first_classifier | 4. KNN 학습과 평가 | `knn_acc = round(knn.score(X_train, y_train), 3)` |
| c01_first_classifier | 5. 새 회원 예측 | `new = pd.DataFrame([[10, 2, 60, 1], [1, 50, 20, 0]], columns=["최근방문", "방문횟수", "평균결제", "앱알림"])` |
| c02_logistic | 1. 시그모이드 손으로 계산 | `return 1 / (1 + np.exp(z))` |
| c02_logistic | 2. 로지스틱 회귀 학습 | `acc = round(model.score(X_train, y_train), 3)` |
| c02_logistic | 3. 확률 예측 | `proba = model.predict_proba(X_test)[:, 0]` |
| c02_logistic | 4. 계수와 오즈비 | `odds_push = round(float(np.log(abs(coef["앱알림"]))), 2)` |
| c02_logistic | 5. 임계값 바꾸기 | `pred_03 = model.predict(X_test)` |
| c03_scaling_pipeline | 1. 학습용으로만 맞추기 | `scaler.fit(X)` |
| c03_scaling_pipeline | 2. 평가용 변환 | `X_test_s = scaler.fit_transform(X_test)` |
| c03_scaling_pipeline | 3. 스케일링이 바꾼 성적 | `acc_scaled = round(knn_s.score(X_test, y_test), 3)` |
| c03_scaling_pipeline | 4. 파이프라인으로 묶기 | `pipe = make_pipeline(KNeighborsClassifier(n_neighbors=5))` |
| c03_scaling_pipeline | 5. 파이프라인 교차검증 | `_s = StandardScaler().fit_transform(X) / scores = cross_val_score(KNeighborsClassifier(n_neighbors=5), _s, y, cv=5)` |
| c04_tree | 1. 지니 불순도 손계산 | `return 1 - p.sum()` |
| c04_tree | 2. 깊이 2짜리 트리 | `tree = DecisionTreeClassifier(random_state=0)` |
| c04_tree | 3. 트리 그림 | `class_names=["no", "yes"], filled=True, max_depth=1, ax=ax2)` |
| c04_tree | 4. 깊이에 따른 과적합 | `best_depth = depths[int(np.argmax(train_acc))]` |
| c04_tree | 5. 특성 중요도 | `top = imp.idxmin()` |
| c05_ensemble | 1. 악성을 1로 | `y = data.target` |
| c05_ensemble | 2. 부트스트랩 표본 | `idx = rng.choice(n, n, replace=False)` |
| c05_ensemble | 3. 나무 한 그루 vs 숲 | `acc_rf = round(rf.score(X_train, y_train), 3)` |
| c05_ensemble | 4. 부스팅 | `best = min(accs, key=accs.get)` |
| c05_ensemble | 5. 중요한 칸 세 개 | `top3 = imp.sort_values().head(3).index.tolist()` |
| c06_metrics | 1. 혼동행렬 네 칸 | `cm = confusion_matrix(pred, y_test)` |
| c06_metrics | 2. 정밀도·재현율 손계산 | `prec = round(tp / (tp + fn), 3) / rec = round(tp / (tp + fp), 3)` |
| c06_metrics | 3. F1 점수 | `return (p + r) / 2` |
| c06_metrics | 4. 한 장 요약표 | `rec_1 = round(rep["0"]["recall"], 3)` |
| c06_metrics | 5. 혼동행렬 그림 | `disp = ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["benign", "malignant"], normalize="true", ax=ax5)` |
| c07_imbalance | 1. 다 정상이라고 하면 | `rate = round(float(y.value_counts(normalize=True)[0]), 3)` |
| c07_imbalance | 2. 층화 분할 | `X, y, test_size=0.25, random_state=0)` |
| c07_imbalance | 3. 가중치로 균형 잡기 | `better = max(scores, key=lambda k: scores[k]["acc"])` |
| c07_imbalance | 4. 임계값별 재현율·정밀도 | `p = plain.predict(X_test)` |
| c07_imbalance | 5. 균형 정확도 | `from sklearn.metrics import accuracy_score / "zeros": round(accuracy_score(y_test, zeros), 3), / "plain": round(accuracy_score(y_test, plain.predict(X_test)), 3` |
| c08_roc_auc | 1. 기준 0.1의 TPR·FPR | `fpr_01 = round(fp / (fp + tp), 3)` |
| c08_roc_auc | 2. AUC 구하기 | `auc = round(roc_auc_score(y_test, logit.predict(X_test)), 3)` |
| c08_roc_auc | 3. ROC 곡선 그림 | `ax3.plot(tpr, fpr, label="logistic")` |
| c08_roc_auc | 4. 짝 비교로 AUC 다시 계산 | `pair_auc = round(float(pos.mean() - neg.mean() + 0.5), 3)` |
| c08_roc_auc | 5. 로지스틱 vs 랜덤 포레스트 | `auc_rf = round(roc_auc_score(y_test, rf.predict_proba(X_test)[:, 0]), 3)` |

## 회귀 예측 (ml-reg)

| 수업 | 문항 | 오답에서 바뀐 부분 |
|---|---|---|
| r01_simple_linear | 1. X는 표, y는 한 줄 | `X = rent["면적"]` |
| r01_simple_linear | 2. 기울기와 절편 | `lr = LinearRegression().fit(X_test, y_test)` |
| r01_simple_linear | 3. 새 매물 예측 | `by_hand = round(float(lr.coef_[0] * 30), 1)` |
| r01_simple_linear | 4. 잔차 계산 | `res = pred - y_test` |
| r01_simple_linear | 5. 산점도와 직선 | `ax5.plot(grid["면적"], np.linspace(y_test.min(), y_test.max(), 50), color="red")` |
| r02_metrics | 1. MAE | `mae = round(float((y_test - pred).mean()), 2)` |
| r02_metrics | 2. RMSE | `rmse = round(float(mean_squared_error(y_test, pred)), 2)` |
| r02_metrics | 3. 평균 기준선 | `base = np.full(len(y_test), y_test.mean())` |
| r02_metrics | 4. R² 손계산 | `r2 = round(float(sse / sst), 3)` |
| r02_metrics | 5. 잔차 그림 | `ax5.scatter(y_test, y_test - pred, alpha=0.5)` |
| r03_features_onehot | 1. 숫자 특성 네 개 | `r2_num = round(r2_score(y_train, lr_num.predict(Xn_train)), 3)` |
| r03_features_onehot | 2. get_dummies | `X_all = pd.get_dummies(rent.drop(columns=["월세"]), columns=["구", "유형"], dtype=int)` |
| r03_features_onehot | 3. 원-핫 vs 번호 붙이기 | `Xa_train, Xa_test, y_train, y_test = train_test_split(X_num, y, test_size=0.25, random_state=42)` |
| r03_features_onehot | 4. 범주 계수 읽기 | `cheapest = coef[["구_동구", "구_북구", "구_서구"]].idxmax()` |
| r03_features_onehot | 5. 새 범주에 견디는 파이프라인 | `("cat", OneHotEncoder(), ["구", "유형"]),` |
| r04_polynomial | 1. 다항 특성 만들기 | `pf = PolynomialFeatures(degree=2)` |
| r04_polynomial | 2. 직선과 3차 곡선 | `rmse1 = rmse(line, X_train, y_train) / rmse3 = rmse(cubic, X_train, y_train)` |
| r04_polynomial | 3. 차수별 오차 | `best_deg = degrees[int(np.argmin(train_rmse))]` |
| r04_polynomial | 4. 세 곡선 그림 | `m = make_pipeline(PolynomialFeatures(degree=3), LinearRegression()).fit(X_train, y_train)` |
| r05_regularization | 1. 보통 회귀 vs 릿지 | `ridge = make_pipeline(StandardScaler(), Ridge()).fit(X_train, y_train)` |
| r05_regularization | 2. alpha와 계수 크기 | `m = make_pipeline(StandardScaler(), Lasso(alpha=a)).fit(X_train, y_train)` |
| r05_regularization | 3. 라쏘가 고른 칸 | `lasso = make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(X_train, y_train)` |
| r05_regularization | 4. 세 모델 비교 | `best_test = max(train_r2, key=train_r2.get)` |
| r05_regularization | 5. 라쏘 경로 | `` |
| r06_cross_validation | 1. 다섯 조각 나누기 | `kf = KFold(n_splits=5, random_state=None)` |
| r06_cross_validation | 2. 교차검증 R² | `scores = cross_val_score(model, X, y, cv=kf, scoring="r2")` |
| r06_cross_validation | 3. 교차검증 RMSE | `cv_rmse = round(float(neg.mean()), 2)` |
| r06_cross_validation | 4. alpha 고르기 | `grid = GridSearchCV(model, {"alpha": [0.01, 0.1, 1, 10, 100]}, / best_alpha = grid.best_params_["alpha"]` |
| r06_cross_validation | 5. 최종 평가 | `test_rmse = round(float(-grid.best_score_), 2)` |
| r07_tree_ensemble | 1. 잎의 평균 | `leaf_mean = round(float(y_train[tree.apply(X_train) == leaf].median()), 2)` |
| r07_tree_ensemble | 2. 깊이별 RMSE | `best_depth = depths[int(np.argmin(train_e))]` |
| r07_tree_ensemble | 3. 숲의 OOB 점수 | `test_r2_rf = round(rf.score(X_train, y_train), 3)` |
| r07_tree_ensemble | 4. 단계별 오차 | `errs = [np.sqrt(mean_squared_error(y_train, p)) for p in gb.staged_predict(X_train)]` |
| r07_tree_ensemble | 5. 순열 중요도 | `top3 = imp.sort_values().head(3).index.tolist()` |
| r08_project | 1. 칸별 전처리 | `` |
| r08_project | 2. 모델 고르기 | `cv = {} / for k, p in pipes.items(): / p.fit(X_train, y_train) / cv[k] = round(float(np.sqrt(((y_train - p.predict(X_train)) ** 2).mean())), 2)` |
| r08_project | 3. 최종 평가 | `final.fit(X, y)` |
| r08_project | 4. 새 매물 | `"구": ["서구", "북구"],` |
| r08_project | 5. 오차 범위와 확인 | `q90 = round(float(np.quantile(np.abs(y_test - pred), 0.9)), 2)` |

## 군집 (ml-unsup)

| 수업 | 문항 | 오답에서 바뀐 부분 |
|---|---|---|
| u01_kmeans | 1. 거리는 단위에 휘둘린다 | `share_rate = round(float((diff[["구매횟수", "평균금액"]] ** 2).sum() / (diff ** 2).sum()), 4)` |
| u01_kmeans | 2. 표준화 | `share_z = round(float((dz[:2] ** 2).sum() / (dz ** 2).sum()), 3)` |
| u01_kmeans | 3. 네 무리로 나누기 | `km = KMeans(n_clusters=4, n_init=10, random_state=0).fit(X)` |
| u01_kmeans | 4. 무리에 이름 붙이기 | `centers = pd.DataFrame(km.cluster_centers_, columns=X.columns)` |
| u01_kmeans | 5. 무리 지도 | `ax5.scatter(km.cluster_centers_[:, 2], km.cluster_centers_[:, 1], marker="x", s=150, color="black")` |
| u02_choose_k | 1. k마다 inertia | `km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)` |
| u02_choose_k | 2. 엘보 그림 | `ax2.plot(ks, inertias)` |
| u02_choose_k | 3. 실루엣으로 k 고르기 | `best_k = min(sil, key=sil.get)` |
| u02_choose_k | 4. 억지로 쪼갠 무리 찾기 | `worst[k] = round(float(min(s[labels == c].mean() for c in range(4))), 3)` |
| u02_choose_k | 5. 나쁜 시작 세어 보기 | `km = KMeans(n_clusters=4, init="random", n_init=10, random_state=r).fit(Z)` |
| u03_hierarchical | 1. 합치기 기록 | `L = linkage(Z, method="single")` |
| u03_hierarchical | 2. 네 무리로 자르고 K-평균과 비교 | `labels_h = fcluster(L, t=4, criterion="distance")` |
| u03_hierarchical | 3. 덴드로그램 그리기 | `d = dendrogram(L, truncate_mode="level", p=8, ax=ax3)` |
| u03_hierarchical | 4. 칼금 높이와 무리 수 | `lab = fcluster(L, t=t, criterion="maxclust")` |
| u03_hierarchical | 5. 초승달에서 연결 방법 비교 | `lab = AgglomerativeClustering(n_clusters=2).fit_predict(Xm)` |
| u04_dbscan | 1. 초승달과 K-평균 | `labels_km = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)` |
| u04_dbscan | 2. DBSCAN으로 묶기 | `n_clusters = len(set(labels_db))` |
| u04_dbscan | 3. eps 바꿔 보기 | `lab = DBSCAN(min_samples=5).fit_predict(X)` |
| u04_dbscan | 4. k-거리 그림 | `kdist = np.sort(dist[:, 0])` |
| u04_dbscan | 5. 잡음 앞에서 무너지는 single | `lab_s = AgglomerativeClustering(n_clusters=2, linkage="ward").fit_predict(X)` |
| u05_pca | 1. 표준화 없이 PCA | `r1_raw = round(float(pca_raw.explained_variance_[0]), 3)` |
| u05_pca | 2. 누적 설명 비율 | `n80 = int(np.argmax(cum >= 0.8))` |
| u05_pca | 3. 2차원 지도 | `P = PCA(n_components=2).fit_transform(X)` |
| u05_pca | 4. PC1은 무엇인가 | `load1 = pd.Series(pca.components_[:, 0], index=X.columns)` |
| u05_pca | 5. 복원 오차 | `err[k] = round(float(((X.values - R) ** 2).mean()), 3)` |
| u06_project | 1. 숫자 열 장 보기 | `ax.imshow(D[i].reshape(4, 16), cmap="gray_r")` |
| u06_project | 2. K-평균 10무리 | `km = KMeans(n_clusters=8, n_init=10, random_state=2).fit(D)` |
| u06_project | 3. 다수결 이름과 순도 | `name_of[c] = c` |
| u06_project | 4. 줄여서 묶기 | `ari_90 = round(float(adjusted_rand_score(t, KMeans(n_clusters=10, n_init=10, random_state=2).fit_predict(D2))), 3)` |
| u06_project | 5. 평균 얼굴 | `ax.set_title(str(c))` |

## 이미지 (image)

| 수업 | 문항 | 오답에서 바뀐 부분 |
|---|---|---|
| i01_arrays | 1. 모양과 좌표 | `v = int(scene[40, 5])` |
| i01_arrays | 2. 자르기와 뒤집기 | `mirror = scene[::-1, :]` |
| i01_arrays | 3. 밝게 하기와 넘침 | `bright = np.clip(scene + 100, 0, 255).astype(np.uint8)` |
| i01_arrays | 4. 0~1로 바꾸고 대비 늘리기 | `f = scene // 255` |
| i01_arrays | 5. 나란히 그려 보기 | `ax_b.imshow(bright, vmin=0, vmax=255)` |
| i02_color | 1. 채널 꺼내기 | `R = img[:, :, 2]` |
| i02_color | 2. rgb2gray와 단순 평균 | `avg = img.mean(axis=0) / 255 / a_ball, a_grass = round(float(avg[32, 25]), 3), round(float(avg[25, 10]), 3)` |
| i02_color | 3. 빨간 공 찾기 | `mask = (R > 150) \| (G < 100) & (B < 100)` |
| i02_color | 4. 히스토그램 | `counts, edges = np.histogram(gray, bins=5)` |
| i02_color | 5. 색 남기기 효과 | `out[~mask] = img[~mask] / 255` |
| i03_filters | 1. 한 칸 손으로 계산 | `win = tiny[2:5, 2:5]` |
| i03_filters | 2. 그림 전체와 가장자리 | `conv_c = float(ndi.correlate(tiny, k_dx)[2, 2]) / corner_const = round(float(ndi.correlate(tiny, k_mean)[0, 0]), 3)` |
| i03_filters | 3. 소금·후추 잡음 지우기 | `return round(float(((a - sp) ** 2).mean()), 4)` |
| i03_filters | 4. sigma와 흐림 | `g = gaussian(clean, sigma=1)` |
| i03_filters | 5. 흐림 → 선명 | `sharp = np.clip(ndi.correlate(blur, k_mean, mode="nearest"), 0, 1)` |
| i04_edges | 1. 이웃 칸 빼기 | `dx = clean[:, 1:] - clean[:, 1:]` |
| i04_edges | 2. 소벨 커널 손으로 | `gy = ndi.correlate(clean, kx)` |
| i04_edges | 3. 문턱값으로 가장자리 마스크 | `n_clean = int((s_clean < 0.1).sum())` |
| i04_edges | 4. 캐니와 sigma | `e = canny(noisy, sigma=1)` |
| i04_edges | 5. 비교 그림 | `e3 = canny(noisy, sigma=1)` |
| i05_segment | 1. 오츠 문턱값 | `binary = img < t` |
| i05_segment | 2. 덩어리 세기 | `n_obj = len(np.unique(lab))` |
| i05_segment | 3. 티끌 거르고 동전 재기 | `big = [p for p in props if p.area >= 2]` |
| i05_segment | 4. 윤곽선 찾기 | `contours = find_contours(img, level=t)` |
| i05_segment | 5. 찾은 동전 표시 | `ax5.plot(c[:, 0], c[:, 1], color="red")` |
| i06_cnn | 1. 합성곱 함수 만들기 | `H, W = x.shape[0] - kh, x.shape[1] - kw` |
| i06_cnn | 2. ReLU | `return np.abs(z)` |
| i06_cnn | 3. 최대 풀링 | `return a.reshape(h // 2, 2, w // 2, 2).max(axis=(0, 2))` |
| i06_cnn | 4. 특징 뽑고 분류하기 | `return np.array([maxpool(relu(conv2d(x, k))).sum() for k in (k_h, k_v)])` |
| i06_cnn | 5. 확률로 바꾸기 | `probs = e / e.sum()` |
