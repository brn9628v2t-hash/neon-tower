# 캐릭터 에셋 수정

초상화의 헤어스타일과 복장을 살려 새로 제작한 16명의 전신 스프라이트입니다. 게임에서는 발 위치를 기준으로 층 높이의 약 45% 크기로 표시합니다.

- sprites/character_00_walk.png 등은 수정용 원본입니다.
- sprites/character_00_walk.webp 등은 게임이 직접 읽는 무손실 파일입니다.
- portraits/character_00.webp 등은 해당 ID의 기존 초상화입니다.
- manifest.json은 파일 경로, 프레임 크기·개수·재생 속도와 발 기준점을 정의합니다.
- gallery.html에서 전신 동작과 초상화를 비교할 수 있습니다.

## 그림 바꾸기

PNG를 편집한 뒤 Python과 Pillow가 설치된 환경에서 이 폴더의 update.py를 실행합니다.

```sh
python assets/characters/update.py
```

완성된 PNG와 WebP를 같은 경로에 함께 커밋합니다. GitHub Pages는 gh-pages 브랜치를 배포하므로 이 브랜치에 변경을 올리면 됩니다. 런타임은 별도 WebP를 읽으므로 그림 교체에는 index.html 재빌드가 필요 없습니다. 배포 후 브라우저를 새로고침하세요.

## 프레임과 기준점

각 시트는 64×96px 프레임을 가로로 배치합니다. 걷기는 전신을 그린 4프레임이며, 다른 동작의 프레임 수는 매니페스트를 따릅니다. 실제 전신 높이는 약 78px입니다. 오른쪽을 보는 모습을 기본으로 그리며 게임이 왼쪽 이동 시 좌우 반전합니다. 프레임마다 발 기준점은 x=29, y=88입니다. 배경은 실제 투명 알파로 유지하세요.

기본 동작은 idle, walk, phone, smoke, talk이며 각 동작별 재생 속도로 반복합니다. 속도는 manifest.json의 해당 동작 fps를 수정합니다. 파일 이름을 바꿀 경우 file 경로도 함께 바꿉니다.

초상화도 portraits/의 WebP를 직접 읽습니다. 같은 경로의 파일을 교체하면 전신과 함께 수정할 수 있습니다.
