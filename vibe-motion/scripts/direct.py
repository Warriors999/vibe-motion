"""Assemble a standalone director brief while retaining MG15 signature and review sections."""
import argparse, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
V=ROOT/'vendor/mg15'
rows=[s.split('\t') for s in (ROOT/'references/routes.tsv').read_text().splitlines()]
def pick(query):
    query=query.casefold()
    matches=[r for n,r in enumerate(rows,1) if query in [f'mg{n:02}',r[0],r[1].casefold(),*r[2].lower().split('|')]]
    if len(matches)!=1:raise ValueError('请用 MG01–MG15、完整目录名或 --list 中的风格名；纯数字可能混淆展厅序号与源码前缀。')
    return matches[0]
def prompt(slug):
    doc=(V/'prompts'/f'{slug}.md').read_text()
    return doc.split('```text\n',1)[1].split('\n```',1)[0]
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('style',nargs='?')
    a.add_argument('--list',action='store_true')
    a.add_argument('--seed',type=Path,help='UTF-8 完整创意稿，替换原片分镜')
    a.add_argument('--raw',action='store_true')
    a.add_argument('--export',type=Path,help='复制完整上游工程到新目录')
    a.add_argument('--mute',action='store_true')
    o=a.parse_args()
    if o.list or not o.style:
        for n,r in enumerate(rows,1):print(f'MG{n:02}',*r[:3])
        return
    try:r=pick(o.style)
    except ValueError as exc:a.error(str(exc))
    slug,name,aliases,verb,check,link=r
    if o.export:
        if o.export.exists() or o.raw or o.seed or o.mute:a.error('工程请单独导出到不存在的目录')
        import shutil
        shutil.copytree(V,o.export,ignore=shutil.ignore_patterns('._*','.DS_Store','node_modules'))
        print(o.export/'demos'/slug)
        return
    p=prompt(slug)
    if o.raw:
        if o.seed or o.mute:a.error('原文模式不能附加改编参数')
        print(p);return
    if o.seed:
        story=o.seed.read_text().strip()
        if not story:a.error('分镜不能为空')
        p=p[:p.index('# Creative seed')]+'# Creative seed\n'+story+'\n\n'+p[p.index('# Signature features'):]
    if o.mute:
        p=re.sub(r'with stereo AAC audio.*?Final file:', 'without audio. Final file:',p,flags=re.S)
        p=re.sub(r'(?m)^4\. Sound\..*?(?=^5\.)','4. Silent film. Verify timing visually.\n',p,flags=re.S)
        p=re.sub(r'(?m)^(?:- )?Sound:.*\n','',p)
        for x,y in [
            ('engineer and sound designer','engineer'),
            ('audio present and at\n   the right loudness','no audio stream'),
            ('that both the\n   picture and the sound read from','for the visual rhythm'),
            ('the music','the visual beat grid'),
            ('sound & sync, ',''),(', loudness, true peak','')]:
            p=p.replace(x,y)
        p='本次明确静音，仅输出视频轨。忽略下文所有音频制作、响度和听感评分要求，节拍仅用于画面。\n'+p
    print(p+'\n\n## 本次动作与复查\n'+verb+check+'\n改编参考 Vincentwei1021 / mg-styles-15 · '+slug+' · MIT\n'+(V/'LICENSE').read_text())
if __name__=='__main__':main()
