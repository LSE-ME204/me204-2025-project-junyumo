

def extract_and_clean_domain(url: str, blacklist: List[str]) -> Optional[str]:
    """
    从URL中提取主域名，并进行清洗和过滤。
    """
    if not isinstance(url, str) or not url.startswith('http'):
        return None
        
    try:
        domain = urlparse(url).netloc
        if not domain:
            return None
            
        # 移除 'www.' 前缀
        if domain.startswith('www.'):
            domain = domain[4:]
        
        # 检查域名是否在黑名单中
        if domain in blacklist:
            return None
            
        return domain
    except Exception:
        return None

def load_allsides_data(path: str) -> pd.DataFrame:
    """
    加载AllSides评级数据CSV文件。
    """
    try:
        df = pd.read_csv(path)
        # 标准化列名以便合并
        df.rename(columns={'name': 'Source', 'bias_rating': 'Bias Rating'}, inplace=True, errors='ignore')
        df.rename(columns={'Source': 'allsides_name', 'Bias Rating': 'bias_rating'}, inplace=True)
        # 清洗域名以便匹配
        df['domain'] = df['allsides_name'].apply(lambda x: urlparse(f"http://{x}").netloc.replace('www.', ''))
        print(f"✅ 成功加载AllSides评级数据，共 {len(df)} 条记录。")
        return df
    except FileNotFoundError:
        print(f"❌ 错误: 找不到AllSides评级文件 '{path}'。请确保文件存在于正确路径。")
        raise

def analyze_and_visualize(final_df: pd.DataFrame):
    """
    对最终合并的数据进行分析和可视化。
    """
    if final_df.empty:
        print("⚠️ 没有可供分析的数据，跳过可视化。")
        return

    # 计算每个社群中，不同偏见评级的域名数量
    analysis = final_df.groupby(['subreddit', 'bias_rating']).size().unstack(fill_value=0)

    # 转换为百分比，以便公平比较
    analysis_percent = analysis.apply(lambda x: (x / x.sum() * 100), axis=1)

    # 定义偏见评级的顺序和颜色，以确保图表清晰
    bias_order = ['Left', 'Lean Left', 'Center', 'Lean Right', 'Right']
    color_palette = {
        'Left': '#0077b6', 
        'Lean Left': '#90e0ef', 
        'Center': '#8a5a91', 
        'Lean Right': '#f08080', 
        'Right': '#d00000'
    }
    
    # 确保所有评级列都存在
    for col in bias_order:
        if col not in analysis_percent.columns:
            analysis_percent[col] = 0
    analysis_percent = analysis_percent[bias_order] # 按定义好的顺序排序

    print("\n--- 分析结果 (百分比) ---")
    print(analysis_percent.round(2))
    print("--------------------------\n")