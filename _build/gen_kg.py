#!/usr/bin/env python3
"""편마다 kg.json·refs.json·meta.json을 만든다 (ai-lab-retrofit 6장 형식)."""
import json, os, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kg')
os.makedirs(OUT, exist_ok=True)
T = lambda x: 'lab:topic/' + x

REFS = {
 'lloyd1982least': ('article-journal', 'Least squares quantization in PCM', [('Lloyd','Stuart P.')], 1982, 'IEEE Transactions on Information Theory'),
 'macqueen1967some': ('paper-conference', 'Some methods for classification and analysis of multivariate observations', [('MacQueen','James')], 1967, 'Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability'),
 'steinhaus1956division': ('article-journal', 'Sur la division des corps matériels en parties', [('Steinhaus','Hugo')], 1956, 'Bulletin de l\'Académie Polonaise des Sciences'),
 'arthur2007kmeanspp': ('paper-conference', 'k-means++: The Advantages of Careful Seeding', [('Arthur','David'),('Vassilvitskii','Sergei')], 2007, 'SODA'),
 'rousseeuw1987silhouettes': ('article-journal', 'Silhouettes: a graphical aid to the interpretation and validation of cluster analysis', [('Rousseeuw','Peter J.')], 1987, 'Journal of Computational and Applied Mathematics'),
 'jain2010data': ('article-journal', 'Data clustering: 50 years beyond K-means', [('Jain','Anil K.')], 2010, 'Pattern Recognition Letters'),
 'jegou2011product': ('article-journal', 'Product quantization for nearest neighbor search', [('Jégou','Hervé'),('Douze','Matthijs'),('Schmid','Cordelia')], 2011, 'IEEE Transactions on Pattern Analysis and Machine Intelligence'),
 'ward1963hierarchical': ('article-journal', 'Hierarchical grouping to optimize an objective function', [('Ward','Joe H.')], 1963, 'Journal of the American Statistical Association'),
 'ester1996density': ('paper-conference', 'A density-based algorithm for discovering clusters in large spatial databases with noise', [('Ester','Martin'),('Kriegel','Hans-Peter'),('Sander','Jörg'),('Xu','Xiaowei')], 1996, 'KDD'),
 'dempster1977maximum': ('article-journal', 'Maximum likelihood from incomplete data via the EM algorithm', [('Dempster','A. P.'),('Laird','N. M.'),('Rubin','D. B.')], 1977, 'Journal of the Royal Statistical Society, Series B'),
 'sculley2010web': ('paper-conference', 'Web-scale k-means clustering', [('Sculley','D.')], 2010, 'WWW'),
}

def page(slug, number, title, about, refs, items, edges, quizzes, sims, basis):
    nodes = []; E = []
    def N(i, t, ko, en, anc, lv=2, d=None, fam='clustering', cov='explained', src=None):
        n = {'id': i, 'type': t, 'label': {'ko': ko, 'en': en}, 'page': slug, 'anchor': anc, 'level': lv, 'status': 'known',
             'confidence': 'high', 'coverage': cov, 'family': fam, 'match': [], 'domain': ['ai']}
        if d: n['definition'] = {'ko': d}
        if src: n['source'] = [{'ref': r, 'loc': ''} for r in src]
        nodes.append(n)
    for it in items: N(*it)
    for (i, ko, anc, target) in sims:
        N(i, 'Simulation', ko, ko, anc, 1); E.append((target, 'demonstratedBy', i, anc))
    for (i, ko, anc, target) in quizzes:
        N(i, 'QuizItem', ko, ko, anc, 1); E.append((i, 'assesses', target, anc))
    for r in refs:
        typ, ttl, au, yr, ct = REFS[r]
        N('lab:work/' + r, 'Work', f'{au[0][0]}{" 외" if len(au) > 1 else ""} ({yr}) {ct}', ttl, '#export', 2)
    for n in nodes:
        if n['type'] == 'Claim':
            for s in n.get('source', []): E.append((n['id'], 'assertedIn', 'lab:work/' + s['ref'], n['anchor']))
    E += edges
    kg = {'version': '1.2', 'page': slug, 'nodes': nodes,
          'edges': [{'s': s, 'p': 'lab:' + p, 'o': o, 'anchor': a, 'confidence': 'high'} for (s, p, o, a) in E]}
    R = []
    for r in refs:
        typ, ttl, au, yr, ct = REFS[r]
        sup = [n['id'] for n in nodes if n['type'] == 'Claim' and any(s['ref'] == r for s in n.get('source', []))]
        R.append({'id': r, 'type': typ, 'title': ttl, 'author': [{'family': f, 'given': g} for f, g in au], 'issued': {'date-parts': [[yr]]},
                  'container-title': ct, 'lab': {'work': 'lab:work/' + r, 'role': 'primary' if r in basis else 'background', 'supports': sup, 'locs': [],
                  'verified': {'title': True, 'author': True, 'year': True, 'container': True, 'pages': False, 'doi': False},
                  'checkedBy': '저자가 알려진 서지 정보로 작성 (쪽수·DOI 대조 안 함)', 'checkedSource': 'page'}})
    meta = {'title': title, 'number': number, 'series': 'K-평균 연구실', 'about': about, 'basedOn': basis, 'educationalLevel': '입문',
            'creator': [{'name': '안상선', 'role': 'author'}], 'contributor': [{'name': 'AI 보조 제작', 'role': 'assistant'}],
            'date': '2026-12-23', 'version': '1.2', 'language': ['ko'], 'license': '', 'url': 'https://adminmrobo.github.io/kmeans_clustering_lab/' + slug + '.html',
            'registry': 'KG_00_registry 0.2', 'learningResourceType': 'interactive explainer', 'seeAlso': '',
            'suggestedCitation': f'안상선 (2026). {title}. K-평균 연구실 {number}, v1.2.'}
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    for n_, o in (('kg.json', kg), ('refs.json', R), ('meta.json', meta)):
        json.dump(o, open(os.path.join(d, n_), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, len(nodes), 'nodes', len(kg['edges']), 'edges')


C='lab:concept/'; M='lab:method/'; L='lab:limitation/'; AN='lab:analogy/'; CL='lab:claim/'; Q='lab:question/'
page('01_kmeans','1부','K-평균은 어떻게 묶을까 — 중심점, 가장 가까운 곳, 평균으로 옮기기',
 [T('clustering'),M+'k-means',C+'centroid',C+'inertia'],
 ['lloyd1982least','macqueen1967some','steinhaus1956division','jain2010data','jegou2011product','sculley2010web'],
 [(M+'k-means','Method','K-평균','k-means','#lv1',1,'정답 없이 데이터를 K개 묶음으로 나누고, 묶음마다 평균 위치(중심점)로 대표하는 방법.'),
  (C+'cluster','Concept','군집(묶음)','cluster','#lv1',1,'서로 거리가 가까운 점들의 모임.'),
  (C+'kmeans-vs-knn','Concept','K-평균과 KNN의 차이','k-means vs k-nearest neighbors','#lv1',2,'K-평균의 K는 묶음 수(비지도), KNN의 K는 이웃 수(지도, 분류는 다수결·회귀는 평균).'),
  (M+'knn-regression','Method','KNN 회귀','k-nearest neighbors regression','#lv1',2,'가장 가까운 이웃 K개의 숫자를 평균해 예측.','clustering','mentioned'),
  (C+'centroid','Concept','중심점','centroid','#lv2',1,'묶음에 든 점들의 평균 위치.'),
  (C+'euclidean-distance','Concept','유클리드 거리','Euclidean distance','#lv3',1,'차이를 제곱해 더한 뒤 루트를 씌운 곧은 거리(피타고라스 정리).'),
  (C+'assignment-step','Concept','배정 단계','assignment step','#lv3',2,'점마다 가장 가까운 중심점의 묶음에 넣는다.'),
  (C+'update-step','Concept','옮기기 단계','update step','#lv4',2,'중심점을 배정된 점들의 평균 위치로 옮긴다.'),
  (M+'lloyd','Method','로이드 반복','Lloyd iteration','#lv4',2,'배정과 옮기기를 배정이 안 바뀔 때까지 번갈아 하는 계산.'),
  (C+'inertia','Concept','관성(묶음 안 제곱합)','inertia / WCSS','#lv5',2,'점과 자기 중심점 사이 거리 제곱의 합. 작을수록 촘촘함.'),
  (C+'convergence','Concept','수렴(멈춤)','convergence','#lv5',2,'배정이 더 바뀌지 않거나 관성이 거의 줄지 않는 상태.'),
  (L+'local-minimum','Limitation','지역 최소','local minimum','#lv5',2,'출발점에 따라 더 낮은 관성이 있는데도 멈출 수 있다.'),
  (L+'inertia-not-for-k','Limitation','관성으로는 K를 못 고름','inertia always falls with K','#duel',2,'K가 커질수록 관성은 계속 줄어 K=데이터 수이면 0이 된다.'),
  (L+'boundary-instability','Limitation','경계 근처 배정의 흔들림','boundary instability','#lv3',3),
  (AN+'laundry','Analogy','빨래 개기 ↔ 정답 없이 묶기','folding laundry','#lv1',1),
  (AN+'meeting-place','Analogy','모임 장소 한가운데 ↔ 중심점','meeting place','#lv2',1),
  (AN+'convenience-store','Analogy','가까운 편의점 ↔ 배정','nearest store','#lv3',1),
  (AN+'food-truck','Analogy','푸드트럭 자리 옮기기 ↔ 로이드 반복','food truck','#lv4',1),
  ('lab:dataset/fish-market','Dataset','Fish Market 물고기 158마리(키 비율·두께 비율)','Fish Market data','#big',1),
  (CL+'lloyd-1957','Claim','배정·평균 반복은 로이드가 1957년 벨 연구소에서 만들었고 1982년 논문으로 나왔다','Lloyd 1957/1982','#old',2,None,'clustering','mentioned',['lloyd1982least']),
  (CL+'macqueen-name','Claim','"k-means"라는 이름은 맥퀸(1967)이 붙였다','MacQueen named k-means','#old',2,None,'clustering','mentioned',['macqueen1967some']),
  (CL+'steinhaus-1956','Claim','묶음 안 흩어짐을 줄이는 생각은 슈타인하우스(1956)에서 나왔다','Steinhaus 1956','#old',3,None,'clustering','mentioned',['steinhaus1956division']),
  (CL+'still-used','Claim','K-평균은 단순·빠름·부품성 덕분에 지금도 고객 묶기, 색 줄이기, 벡터 검색 색인에 쓰인다','k-means still widely used','#old',2,None,'clustering','mentioned',['jain2010data','jegou2011product','sculley2010web']),
  (CL+'fish-k3','Claim','물고기 체형(표준화)으로 K=3이면 관성 45.9에서 멈춘다(이 페이지 계산)','fish K=3 inertia 45.9','#lv5',2),
  (Q+'how-choose-k','Question','관성 말고 무엇으로 K를 고를까?','How to choose K?','#duel',2)],
 [(M+'k-means','broader',T('clustering'),'#lv1'),(C+'kmeans-vs-knn','broader',T('clustering'),'#lv1'),(C+'centroid','broader',T('clustering'),'#lv2'),(C+'euclidean-distance','broader',T('clustering'),'#lv3'),(C+'assignment-step','broader',T('clustering'),'#lv3'),(C+'update-step','broader',T('clustering'),'#lv4'),(C+'inertia','broader',T('clustering'),'#lv5'),(C+'convergence','broader',T('clustering'),'#lv5'),(M+'lloyd','broader',T('clustering'),'#lv4'),(L+'local-minimum','broader',T('clustering'),'#lv5'),(L+'inertia-not-for-k','broader',T('clustering'),'#duel'),(L+'boundary-instability','broader',T('clustering'),'#lv3'),(M+'k-means','relatedTo',T('unsupervised-learning'),'#lv1'),(C+'cluster','broader',T('clustering'),'#lv1'),
  (C+'kmeans-vs-knn','relatedTo',T('knn'),'#lv1'),(M+'knn-regression','broader',T('knn'),'#lv1'),(M+'k-means','contrastsWith',T('knn'),'#lv1'),
  (C+'centroid','partOf',M+'k-means','#lv2'),(C+'euclidean-distance','partOf',C+'assignment-step','#lv3'),(C+'assignment-step','partOf',M+'lloyd','#lv3'),(C+'update-step','partOf',M+'lloyd','#lv4'),(M+'lloyd','partOf',M+'k-means','#lv4'),
  (C+'centroid','prerequisiteOf',C+'assignment-step','#lv3'),(C+'assignment-step','prerequisiteOf',C+'update-step','#lv4'),(C+'update-step','prerequisiteOf',C+'inertia','#lv5'),
  (M+'k-means','evaluatedBy',C+'inertia','#lv5'),(C+'inertia','relatedTo',C+'convergence','#lv5'),
  (M+'k-means','hasLimitation',L+'local-minimum','#lv5'),(M+'k-means','hasLimitation',L+'inertia-not-for-k','#duel'),(C+'assignment-step','hasLimitation',L+'boundary-instability','#lv3'),
  (AN+'laundry','analogyOf',C+'cluster','#lv1'),(AN+'meeting-place','analogyOf',C+'centroid','#lv2'),(AN+'convenience-store','analogyOf',C+'assignment-step','#lv3'),(AN+'food-truck','analogyOf',M+'lloyd','#lv4'),
  (M+'k-means','evaluatedOn','lab:dataset/fish-market','#big'),(CL+'lloyd-1957','supports',M+'lloyd','#old'),(CL+'macqueen-name','supports',M+'k-means','#old'),(CL+'steinhaus-1956','supports',C+'inertia','#old'),(CL+'still-used','supports',M+'k-means','#old'),(CL+'fish-k3','supports',C+'convergence','#lv5'),
  (L+'inertia-not-for-k','raises',Q+'how-choose-k','#duel')],
 [('lab:quiz/p01-lv1-1','K-평균과 KNN의 차이','#lv1',C+'kmeans-vs-knn'),('lab:quiz/p01-lv2-1','중심점 계산','#lv2',C+'centroid'),('lab:quiz/p01-lv3-1','거리 계산','#lv3',C+'euclidean-distance'),
  ('lab:quiz/p01-lv4-1','새 중심점','#lv4',C+'update-step'),('lab:quiz/p01-lv5-1','관성은 늘지 않는다','#lv5',C+'inertia')],
 [('lab:sim/p01-fish','도구 1 이름표 뗀 물고기','#lv1',C+'cluster'),('lab:sim/p01-centroid','도구 2 종류별 중심점','#lv2',C+'centroid'),('lab:sim/p01-assign','도구 3 새 물고기 배정기','#lv3',C+'assignment-step'),
  ('lab:sim/p01-step','도구 4 한 바퀴씩 돌리기','#lv4',M+'lloyd'),('lab:sim/p01-inertia','도구 5 관성 기록기','#lv5',L+'local-minimum'),('lab:sim/p01-duel','대결 K별 관성 측정기','#duel',L+'inertia-not-for-k')],
 ['lloyd1982least','macqueen1967some'])

page('02_choose_k','2부','K는 몇 개가 좋을까 — 엘보, 단위 맞추기, k-means++, 실루엣',
 [T('clustering'),M+'elbow',M+'k-means-plus-plus',C+'silhouette'],
 ['arthur2007kmeanspp','rousseeuw1987silhouettes'],
 [(M+'elbow','Method','엘보 방법','elbow method','#lv1',2,'K별 관성 그래프에서 줄어든 폭이 갑자기 작아지는 곳을 K로 고른다.'),
  (C+'standardization','Concept','표준화(단위 맞추기)','standardization','#lv2',2,'z = (x − 평균) ÷ 표준편차로 숫자마다 폭을 맞춘다.'),
  (M+'k-means-plus-plus','Method','k-means++','k-means++','#lv3',2,'다음 출발 중심점을 이미 고른 중심점까지 거리의 제곱에 비례한 확률로 뽑는다.'),
  (C+'silhouette','Concept','실루엣 점수','silhouette score','#lv4',2,'s = (b − a) ÷ max(a, b). −1~1, 높을수록 잘 나뉨.'),
  (L+'spherical-assumption','Limitation','둥근 덩어리 가정','spherical cluster assumption','#lv5',2,'경계가 수직이등분선(직선)이라 구부러진 무리를 잘 못 나눈다.'),
  (L+'scale-dominance','Limitation','큰 단위 숫자의 독차지','scale dominance','#lv2',2,'표준화하지 않으면 폭이 큰 숫자가 거리를 좌우한다.'),
  (L+'cluster-not-label','Limitation','묶음은 정답 이름과 다르다','clusters are not labels','#duel',2,'실루엣이 높아도 묶음이 원하는 범주(종류)와 맞는다는 보장은 없다.'),
  (C+'calinski-harabasz','Term','칼린스키-하라바즈 점수','Calinski-Harabasz index','#sum',3,None,'clustering','mentioned'),
  (C+'davies-bouldin','Term','데이비스-볼딘 점수','Davies-Bouldin index','#sum',3,None,'clustering','mentioned'),
  (M+'dbscan','Method','DBSCAN','DBSCAN','#lv5',3,None,'clustering','mentioned'),
  (M+'gmm','Method','가우스 혼합','Gaussian mixture model','#lv5',3,None,'clustering','mentioned'),
  (AN+'extra-staff','Analogy','직원 한 명 더 뽑기 ↔ 엘보','extra staff','#lv1',1),(AN+'currency','Analogy','원과 달러 섞어 더하기 ↔ 단위 맞추기','currencies','#lv2',1),
  (AN+'stores','Analogy','매장 자리 떨어뜨려 내기 ↔ k-means++','store sites','#lv3',1),(AN+'club','Analogy','동아리 자리 바꾸기 ↔ 실루엣','club fit','#lv4',1),
  (CL+'kpp-squared','Claim','k-means++는 거리의 제곱에 비례한 확률로 출발점을 고른다(원자료의 "거리에 비례"를 바로잡음)','D² sampling','#lv3',2,None,'clustering','explained',['arthur2007kmeanspp']),
  (CL+'silhouette-def','Claim','실루엣은 루소(1987)가 제안한 묶음 해석 도구다','Rousseeuw 1987','#lv4',2,None,'clustering','explained',['rousseeuw1987silhouettes']),
  (CL+'fish-k3-best','Claim','물고기 체형에서 엘보와 실루엣(0.673) 모두 K=3을 가리킨다(이 페이지 계산)','fish K=3','#lv4',2),
  (Q+'name-clusters','Question','묶음의 이름과 쓸모는 누가 어떻게 확인할까?','Who names clusters?','#duel',2)],
 [(M+'elbow','broader',T('clustering'),'#lv1'),(C+'standardization','broader',T('feature-engineering'),'#lv2'),(M+'k-means-plus-plus','broader',T('clustering'),'#lv3'),(C+'silhouette','broader',T('clustering'),'#lv4'),
  (M+'dbscan','broader',T('clustering'),'#lv5'),(M+'gmm','broader',T('density-estimation'),'#lv5'),
  (M+'elbow','prerequisiteOf',C+'silhouette','#lv4'),(C+'standardization','prerequisiteOf',M+'k-means-plus-plus','#lv3'),
  (L+'scale-dominance','addressedBy',C+'standardization','#lv2'),(L+'spherical-assumption','addressedBy',M+'dbscan','#lv5'),(L+'spherical-assumption','addressedBy',M+'gmm','#lv5'),
  (M+'elbow','contrastsWith',C+'silhouette','#lv4'),(C+'calinski-harabasz','relatedTo',C+'silhouette','#sum'),(C+'davies-bouldin','relatedTo',C+'silhouette','#sum'),
  (AN+'extra-staff','analogyOf',M+'elbow','#lv1'),(AN+'currency','analogyOf',C+'standardization','#lv2'),(AN+'stores','analogyOf',M+'k-means-plus-plus','#lv3'),(AN+'club','analogyOf',C+'silhouette','#lv4'),
  (CL+'kpp-squared','supports',M+'k-means-plus-plus','#lv3'),(CL+'silhouette-def','supports',C+'silhouette','#lv4'),(CL+'fish-k3-best','supports',M+'elbow','#lv4'),
  (L+'cluster-not-label','raises',Q+'name-clusters','#duel'),(L+'spherical-assumption','broader',T('clustering'),'#lv5'),(L+'scale-dominance','broader',T('clustering'),'#lv2'),(L+'cluster-not-label','broader',T('clustering'),'#duel'),(C+'calinski-harabasz','broader',T('clustering'),'#sum'),(C+'davies-bouldin','broader',T('clustering'),'#sum')],
 [('lab:quiz/p02-lv1-1','꺾인 곳 찾기','#lv1',M+'elbow'),('lab:quiz/p02-lv2-1','표준점수','#lv2',C+'standardization'),('lab:quiz/p02-lv3-1','거리 제곱 확률','#lv3',M+'k-means-plus-plus'),
  ('lab:quiz/p02-lv4-1','실루엣 계산','#lv4',C+'silhouette'),('lab:quiz/p02-lv5-1','K-평균이 약한 모양','#lv5',L+'spherical-assumption')],
 [('lab:sim/p02-elbow','도구 1 엘보 그래프','#lv1',M+'elbow'),('lab:sim/p02-scale','도구 2 단위 맞추기 비교','#lv2',L+'scale-dominance'),('lab:sim/p02-init','도구 3 출발점 200번','#lv3',M+'k-means-plus-plus'),
  ('lab:sim/p02-sil','도구 4 실루엣','#lv4',C+'silhouette'),('lab:sim/p02-moons','도구 5 초승달','#lv5',L+'spherical-assumption'),('lab:sim/p02-duel','대결 정답표 맞대기','#duel',L+'cluster-not-label')],
 ['arthur2007kmeanspp','rousseeuw1987silhouettes'])

page('03_other_methods','3부','K-평균이 못 묶는 모양은 누가 묶을까 — 계층 군집, DBSCAN, 가우스 혼합',
 [T('clustering'),M+'hierarchical-clustering',M+'dbscan',M+'gmm'],
 ['ward1963hierarchical','ester1996density','dempster1977maximum'],
 [(M+'hierarchical-clustering','Method','계층 군집(병합형)','agglomerative hierarchical clustering','#lv1',2,'가장 가까운 두 묶음을 하나가 남을 때까지 합치고, 가계도를 원하는 높이에서 자른다.'),
  (C+'dendrogram','Concept','덴드로그램(가계도)','dendrogram','#lv1',2,'합친 순서와 높이를 그린 나무 그림.'),
  (C+'ward-linkage','Concept','Ward 연결','Ward linkage','#lv1',3,'합쳤을 때 관성이 가장 적게 느는 두 묶음을 합치는 규칙.'),
  (M+'dbscan','Method','DBSCAN','DBSCAN','#lv2',2,'반경 eps 안 이웃이 min_samples 이상인 핵심점을 따라 묶음을 번지게 하고, 외딴 점은 잡음(−1)으로 둔다.'),
  (C+'core-point','Concept','핵심점·경계점·잡음점','core, border and noise points','#lv2',2),
  (M+'gmm','Method','가우스 혼합','Gaussian mixture model','#lv3',2,'종 모양 분포 K개의 섞임으로 보고 점마다 묶음별 확률을 준다.'),
  (C+'soft-assignment','Concept','부드러운 배정(확률)','soft assignment','#lv3',2,'한 점의 묶음별 확률 합은 1.'),
  (M+'em','Method','EM 반복','expectation-maximization','#lv3',3,'확률 계산과 평균·퍼짐 다시 계산을 번갈아 하는 반복.'),
  (C+'outlier','Concept','튀는 값','outlier','#lv5',2,'무리와 동떨어진 값. 평균(중심점)을 끌어당긴다.'),
  (M+'k-medoids','Method','K-메도이드','k-medoids','#lv5',3,None,'clustering','mentioned'),
  (L+'eps-sensitivity','Limitation','eps에 민감함','sensitivity to eps','#lv2',2,'eps가 작으면 쪼개지고 크면 붙는다.'),
  (L+'hier-cost','Limitation','계층 군집의 계산량','computational cost of hierarchical clustering','#lv1',2,'점 수의 제곱만큼 거리를 저장하고 세제곱에 가깝게 시간이 든다.'),
  (L+'mean-outlier','Limitation','평균은 튀는 값에 끌려감','mean is sensitive to outliers','#lv5',2),
  (AN+'family-tree','Analogy','족보 ↔ 계층 군집','family tree','#lv1',1),(AN+'festival','Analogy','축제 인파 지도 ↔ DBSCAN','festival crowd','#lv2',1),
  (AN+'mixed-breed','Analogy','혼혈 견종 추정 ↔ 가우스 혼합','mixed-breed dog','#lv3',1),(AN+'toolbox','Analogy','공구 상자 ↔ 방법 고르기','toolbox','#lv4',1),(AN+'dinner-place','Analogy','회식 장소 평균 ↔ 튀는 값','team dinner place','#lv5',1),
  (CL+'fish-ward-k3','Claim','물고기 체형 가계도는 K=3 아래에서 높이가 6.2→12.9로 크게 뛰고, 묶음은 K-평균과 대부분 같다(이 페이지 계산)','fish Ward K=3','#lv1',2),
  (CL+'moons-dbscan','Claim','초승달 두 개는 DBSCAN(eps 0.25)이 100% 맞히고 K-평균은 76% 근처(이 페이지 계산)','moons DBSCAN','#lv2',2,None,'clustering','explained',['ester1996density']),
  (CL+'long-gmm','Claim','길쭉한 덩어리에서는 가우스 혼합이 약 98%, K-평균이 약 60%를 맞힌다(이 페이지 계산)','elongated blobs GMM','#lv4',2,None,'clustering','explained',['dempster1977maximum']),
  (CL+'ward-objective','Claim','Ward(1963)는 묶음 안 흩어짐 증가를 최소로 하는 합치기를 제안했다','Ward 1963','#lv1',3,None,'clustering','mentioned',['ward1963hierarchical']),
  (Q+'which-method','Question','내 데이터에는 어떤 묶기 방법이 맞을까?','Which clustering method?','#sum',2)],
 [(M+'hierarchical-clustering','broader',T('clustering'),'#lv1'),(M+'dbscan','broader',T('clustering'),'#lv2'),(M+'gmm','broader',T('clustering'),'#lv3'),(M+'k-medoids','broader',T('clustering'),'#lv5'),
  (C+'dendrogram','partOf',M+'hierarchical-clustering','#lv1'),(C+'ward-linkage','partOf',M+'hierarchical-clustering','#lv1'),(C+'core-point','partOf',M+'dbscan','#lv2'),(C+'soft-assignment','partOf',M+'gmm','#lv3'),(M+'em','partOf',M+'gmm','#lv3'),
  (C+'dendrogram','broader',T('clustering'),'#lv1'),(C+'ward-linkage','broader',T('clustering'),'#lv1'),(C+'core-point','broader',T('clustering'),'#lv2'),(C+'soft-assignment','broader',T('clustering'),'#lv3'),(M+'em','broader',T('clustering'),'#lv3'),(C+'outlier','broader',T('clustering'),'#lv5'),
  (L+'eps-sensitivity','broader',T('clustering'),'#lv2'),(L+'hier-cost','broader',T('clustering'),'#lv1'),(L+'mean-outlier','broader',T('clustering'),'#lv5'),
  (M+'dbscan','hasLimitation',L+'eps-sensitivity','#lv2'),(M+'hierarchical-clustering','hasLimitation',L+'hier-cost','#lv1'),(C+'outlier','raises',L+'mean-outlier','#lv5'),
  (M+'dbscan','contrastsWith',M+'gmm','#lv4'),(M+'hierarchical-clustering','contrastsWith',M+'dbscan','#lv4'),(C+'soft-assignment','contrastsWith',C+'outlier','#lv3'),
  (C+'dendrogram','prerequisiteOf',C+'ward-linkage','#lv1'),(C+'core-point','prerequisiteOf',L+'eps-sensitivity','#lv2'),(C+'soft-assignment','prerequisiteOf',M+'em','#lv3'),
  (L+'mean-outlier','addressedBy',M+'dbscan','#lv5'),(L+'mean-outlier','addressedBy',M+'k-medoids','#lv5'),
  (AN+'family-tree','analogyOf',M+'hierarchical-clustering','#lv1'),(AN+'festival','analogyOf',M+'dbscan','#lv2'),(AN+'mixed-breed','analogyOf',M+'gmm','#lv3'),(AN+'toolbox','analogyOf',Q+'which-method','#lv4'),(AN+'dinner-place','analogyOf',L+'mean-outlier','#lv5'),
  (CL+'fish-ward-k3','supports',M+'hierarchical-clustering','#lv1'),(CL+'moons-dbscan','supports',M+'dbscan','#lv2'),(CL+'long-gmm','supports',M+'gmm','#lv4'),(CL+'ward-objective','supports',C+'ward-linkage','#lv1'),
  (Q+'which-method','relatedTo',T('clustering'),'#sum')],
 [('lab:quiz/p03-lv1-1','덴드로그램 자르기','#lv1',C+'dendrogram'),('lab:quiz/p03-lv2-1','잡음점 찾기','#lv2',C+'core-point'),('lab:quiz/p03-lv3-1','확률의 합','#lv3',C+'soft-assignment'),
  ('lab:quiz/p03-lv4-1','타원 무리 방법','#lv4',M+'gmm'),('lab:quiz/p03-lv5-1','평균과 중앙값','#lv5',C+'outlier')],
 [('lab:sim/p03-dendro','도구 1 가계도 자르기','#lv1',C+'dendrogram'),('lab:sim/p03-dbscan','도구 2 DBSCAN 반경','#lv2',L+'eps-sensitivity'),('lab:sim/p03-gmm','도구 3 확률 지도','#lv3',C+'soft-assignment'),
  ('lab:sim/p03-compare','도구 4 네 방법 비교','#lv4',Q+'which-method'),('lab:sim/p03-outlier','도구 5 외딴 점','#lv5',L+'mean-outlier'),('lab:sim/p03-duel','대결 결과와 시간','#duel',L+'hier-cost')],
 ['ward1963hierarchical','ester1996density','dempster1977maximum'])
