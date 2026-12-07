# 推送到 GitHub 完整指南

本地仓库已初始化并完成首次提交（`30e6cca`），共 19,420 个文件、438MB，无超过 100MB 的单文件。

## 第一步：在 GitHub 网页上创建空仓库

打开 https://github.com/new ，填写：

- **Repository name**：任意，例如 `dexin-map`
- **Description**：可选
- **Public / Private**：按需选择
- **⚠️ 不要勾选** "Add a README file"、".gitignore"、"license" 中的任何一个
  （必须保持空仓库，否则本地首次 push 会被拒绝）

点 **Create repository**。

## 第二步：推送

创建后，GitHub 页面会显示仓库地址。在终端执行（把 `<用户名>` 和 `<仓库名>` 换成你的实际值）：

```bash
cd /workspace/dexin-map
git remote add origin https://github.com/<用户名>/<仓库名>.git
git branch -M main
git push -u origin main
```

如果 push 时要求认证：GitHub 已不支持密码登录，需要用 **Personal Access Token (PAT)**。
生成地址：https://github.com/settings/tokens → Generate new token (classic) → 勾选 `repo` 权限 → 生成后把 token 当作密码输入。

## 第三步：开启 GitHub Pages

推送成功后，进入仓库页面：

**Settings → Pages → Build and deployment**

- **Source**：`Deploy from a branch`
- **Branch**：`main`，目录选 `/ (root)`
- 点 **Save**

等待 1-2 分钟部署完成，访问地址：

```
https://<用户名>.github.io/<仓库名>/
```

## 重要提醒

1. **必须保持文件原样**：离线清单里的文件都有 SHA256 校验，GitHub Pages 不会修改文件内容，正常访问没问题。但如果你在 GitHub 网页上在线编辑任何文件，Service Worker 的校验会失败，地图可能无法加载。

2. **不要启用 Jekyll 主题**：仓库根目录已有 `.nojekyll` 空文件，确保 GitHub Pages 用静态文件服务器直接提供，跳过 Jekyll 处理。这个文件不要删。

3. **反馈提交功能**：`api/feedback` 是 POST 接口，静态托管无法接收。页面上的反馈入口点了不会真正发送，这是静态托管的固有限制，不影响其他功能。

4. **运营数据快照**：`api/ops/snapshot` 和 `api/ops/about` 是 2026-12-03 抓取的原站真实快照，不会自动更新。原站更新公告/道路名后，需要手动重新抓取替换。

5. **19,420 个文件首次 push 会较慢**：瓦片有 19,346 个小文件，push 可能需要几分钟，属于正常现象。

## 验证部署成功

部署后打开 `https://<用户名>.github.io/<仓库名>/`，确认：

- [ ] 地图正常显示，不是空白页
- [ ] 影像瓦片、建筑轮廓、POI 标注都在
- [ ] 道路名称标注（如"厂东路""炼钢4#路"）可见
- [ ] 手机浏览器打开后定位正常（电脑浏览器会提示定位超时，正常现象）
