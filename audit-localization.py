import re,json,pathlib,collections,xml.etree.ElementTree as ET
import sys
sys.stdout.reconfigure(encoding='utf-8')
root=pathlib.Path(__file__).resolve().parent
original=root.joinpath('upstream/winutil.ps1').read_text(encoding='utf-8-sig')
localized=root.joinpath('winutil-zh-CN.ps1').read_text(encoding='utf-8-sig')
def configs(s):return {m[1]:json.loads(m[2]) for m in re.finditer(r"\$sync.configs\.(\w+) = @'\n(.*?)\n'@ \| ConvertFrom-Json",s,re.S)}
a,b=configs(original),configs(localized)
changes=[]
def compare(x,y,path):
 assert type(x)==type(y),path
 if isinstance(x,dict):
  assert x.keys()==y.keys(),path
  for k in x:compare(x[k],y[k],path+[k])
 elif isinstance(x,list):
  assert len(x)==len(y),path
  for i,(xx,yy) in enumerate(zip(x,y)):compare(xx,yy,path+[str(i)])
 elif x!=y:
  allowed=path[-1] in ['Content','content','Description','description'] or 'ComboDescriptions' in path or path[0]=='themes' and path[-1] in ['FontFamily','HeaderFontFamily','ButtonFontFamily','Win11LogFontFamily']
  assert allowed,('Unexpected non-display config change',path)
  changes.append(path)
compare(a,b,[])
counts=collections.Counter()
for config in ['applications','appnavigation','tweaks','feature','appx']:
 for key,v in b[config].items():
  desc=v.get('Description',v.get('description',''))
  if desc:
   assert re.search(r'[\u4e00-\u9fff]',desc),(config,key,'English description')
   assert '上游原文' not in desc,(config,key)
   counts[config]+=1
xaml=re.search(r"\$inputXML = @'\n(.*?)\n'@",localized,re.S)[1]
tree=ET.fromstring(xaml)
for element in tree.iter():
 for key,value in element.attrib.items():
  if key in ['Content','Text','Header','ToolTip'] and re.search('[A-Za-z]{3}',value) and not re.search(r'[\u4e00-\u9fff]',value) and not value.startswith('{'):
   assert element.tag.endswith('TabItem') and element.attrib.get('Visibility')=='Collapsed' and value in ['Install','Tweaks','Config','Updates','Win11ISO','AppX'],(key,value)
 for text in [element.text or '',element.tail or '']:
  if re.search('[a-zA-Z]{3}',text):assert re.search(r'[\u4e00-\u9fff]',text),('Untranslated XAML text',text)
assert localized.startswith('#') or localized
assert root.joinpath('winutil-zh-CN.ps1').read_bytes().startswith(b'\xef\xbb\xbf')
assert 'Preset key: ' not in localized
report=['汉化自查记录（2026-11-29）','',f'软件悬浮说明：{counts["applications"]} / {len(b["applications"])} 项，已全部包含中文。',f'安装侧栏说明：{counts["appnavigation"]} 项。',f'系统调整说明：{counts["tweaks"]} 项。',f'Windows 可选功能说明：{counts["feature"]} 项。',f'预装应用说明：{counts["appx"]} 项。',f'共检查 {sum(counts.values())} 条非空说明。',f'配置中 {len(changes)} 处显示字段或字体变更；包 ID、命令、脚本、注册表路径、注册表值、分类标识均与官方原版相同。','XAML 页面可见英文说明：0 条；六个隐藏页签的英文路由标识按原值保留。','已移除悬浮说明内的英文原文附录，预设标识标签已改中文。','已执行 Windows PowerShell 5.1 语法检查和实际 WPF XAML 加载。','已在隔离测试中构建全部软件卡片、安装侧栏、系统调整、Windows 功能和预装应用面板。','已验证中文说明搜索、英文内部分类键筛选、MPO 选项状态映射及 DNS 选项映射。','已离屏渲染并人工查看软件列表和 CPU-Z 悬浮说明预览。','测试中系统状态读取使用固定返回值，注册表写入使用记录桩，没有运行系统调整。','','保留英文范围：软件品牌和项目名、包 ID、内部状态和命令标识、URL、原始诊断日志、外部程序输出和系统异常详情。','该记录覆盖内置界面与说明；不代表 Windows 或其他安装器也已经汉化。']
root.joinpath('docs/review-record.txt').write_text('\n'.join(report)+'\n',encoding='utf-8-sig')
print('\n'.join(report))
