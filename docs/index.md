# My Project
![**This is a Figure**](./IMG_0081.JPG)

<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>社群参与率分组条形图</title>
    <!-- 引入 Tailwind CSS 用于快速美化页面 -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- 引入 Chart.js 用于绘制图表 -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        /* 使用更适合阅读的字体 */
        body {
            font-family: 'Inter', sans-serif;
        }
    </style>
</head>
<body class="bg-gray-50 flex items-center justify-center min-h-screen p-4">
    <div class="w-full max-w-6xl bg-white p-6 rounded-xl shadow-lg">
        <!-- 图表将在这里渲染 -->
        <canvas id="engagementChart"></canvas>
    </div>

    <script>
        /**
         * ===================================================================
         * 数据传入和图表渲染函数
         * ===================================================================
         * * 使用方法:
         * 1. 在您的后端或Python环境中，将您的DataFrame转换为JSON格式。
         * 例如，在Pandas中:
         * json_data = df_by_consist.to_json(orient='records')
         * * 2. 将这个JSON字符串传递到前端。
         * * 3. 调用下面的 renderChart 函数，并将您的数据作为参数传入。
         * 例如:
         * const myData = JSON.parse(json_data_from_python);
         * renderChart(myData);
         *
         */

        // 用于存储当前图表实例，方便销毁和重建
        let currentChart = null;

        function renderChart(rawData) {
            // 如果已有图表实例，先销毁它，防止重叠
            if (currentChart) {
                currentChart.destroy();
            }

            // 1. 准备图表标签和数据集结构
            const communities = ['Conservative', 'politics', 'ukpolitics', 'unitedkingdom'];
            const biases = ['left', 'left-center', 'neutral', 'right-center', 'right'];
            
            // 定义直观的颜色映射，符合政治光谱习惯
            const colorMap = {
                'left': 'rgba(59, 130, 246, 0.7)', // Blue
                'left-center': 'rgba(96, 165, 250, 0.7)', // Light Blue
                'neutral': 'rgba(107, 114, 128, 0.7)', // Gray
                'right-center': 'rgba(248, 113, 113, 0.7)', // Light Red
                'right': 'rgba(239, 68, 68, 0.7)' // Red
            };
            
            const borderColorMap = {
                'left': 'rgb(59, 130, 246)',
                'left-center': 'rgb(96, 165, 250)',
                'neutral': 'rgb(107, 114, 128)',
                'right-center': 'rgb(248, 113, 113)',
                'right': 'rgb(239, 68, 68)'
            };

            // 2. 转换数据为 Chart.js 需要的格式
            const datasets = biases.map(bias => {
                const data = communities.map(community => {
                    // 注意：您的SQL查询将列名命名为 Enagement_rate，这里需要匹配
                    const entry = rawData.find(d => d.community === community && d.bias === bias);
                    return entry ? entry.Enagement_rate : null;
                });
                
                return {
                    label: bias,
                    data: data,
                    backgroundColor: colorMap[bias],
                    borderColor: borderColorMap[bias],
                    borderWidth: 1,
                    borderRadius: 4,
                };
            });

            // 3. 获取 canvas 元素并创建图表
            const ctx = document.getElementById('engagementChart').getContext('2d');
            currentChart = new Chart(ctx, { // 将新图表实例赋值给 currentChart
                type: 'bar',
                data: {
                    labels: communities,
                    datasets: datasets
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        title: {
                            display: true,
                            text: '各社群对不同偏见新闻来源的参与率对比',
                            font: { size: 20, weight: 'bold' },
                            padding: { top: 10, bottom: 30 }
                        },
                        legend: { position: 'top' },
                        tooltip: {
                            callbacks: {
                                label: function(context) {
                                    let label = context.dataset.label || '';
                                    if (label) { label += ': '; }
                                    if (context.parsed.y !== null) {
                                        label += context.parsed.y + '%';
                                    }
                                    return label;
                                }
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            title: { display: true, text: '参与率 (Engagement Rate %)', font: { size: 14 } }
                        },
                        x: {
                            title: { display: true, text: '社群 (Community)', font: { size: 14 } }
                        }
                    }
                }
            });
        }

        // --- 示例用法 ---
        // 这是为了让页面初次加载时能显示一个图表。
        // 在实际使用中，您应该用您从后端获取的数据替换这里的 sampleData。
        const sampleData = [
            { community: 'Conservative', bias: 'neutral', Enagement_rate: 21.8 },
            { community: 'Conservative', bias: 'right', Enagement_rate: 16.9 },
            { community: 'Conservative', bias: 'left-center', Enagement_rate: 16.0 },
            { community: 'Conservative', bias: 'right-center', Enagement_rate: 15.8 },
            { community: 'politics', bias: 'neutral', Enagement_rate: 71.6 },
            { community: 'politics', bias: 'right', Enagement_rate: 71.0 },
            { community: 'politics', bias: 'left', Enagement_rate: 65.5 },
            { community: 'politics', bias: 'left-center', Enagement_rate: 65.4 },
            { community: 'politics', bias: 'right-center', Enagement_rate: 51.7 },
            { community: 'ukpolitics', bias: 'right', Enagement_rate: 36.0 },
            { community: 'ukpolitics', bias: 'neutral', Enagement_rate: 32.8 },
            { community: 'ukpolitics', bias: 'right-center', Enagement_rate: 32.3 },
            { community: 'ukpolitics', bias: 'left-center', Enagement_rate: 28.4 },
            { community: 'unitedkingdom', bias: 'neutral', Enagement_rate: 36.7 },
            { community: 'unitedkingdom', bias: 'left-center', Enagement_rate: 33.9 },
            { community: 'unitedkingdom', bias: 'right', Enagement_rate: 29.9 },
            { community: 'unitedkingdom', bias: 'right-center', Enagement_rate: 27.9 },
        ];

        // 页面加载时使用示例数据渲染图表
        renderChart(sampleData);

    </script>
</body>
</html>
