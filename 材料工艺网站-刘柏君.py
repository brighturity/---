from flask import Flask, render_template_string

app = Flask(__name__)

# 个人信息数据
personal_info = {
    "name": "刘柏君",
    "gender": "女",
    "school": "山东建筑大学",
    "major": "工业设计",
    "grade": "大二",
    "hometown": "山东济南",
    "motto": "设计源于生活，创意点亮未来",
    "interests": [
        {"name": "设计创作", "desc": "产品设计、UI/UX设计、手绘草图"},
        {"name": "艺术活动", "desc": "校园绘画比赛、设计作品展"},
        {"name": "户外运动", "desc": "徒步旅行、羽毛球、慢跑"},
        {"name": "社会实践", "desc": "志愿者活动、校园社团"},
        {"name": "技能学习", "desc": "CAD、PS、AI、Rhino软件学习"}
    ],
    "skills": [
        {"name": "设计软件", "level": 85, "tools": "Photoshop、Illustrator、AutoCAD、Rhino"},
        {"name": "手绘能力", "level": 90, "tools": "产品草图、透视绘画、色彩搭配"},
        {"name": "创新思维", "level": 88, "tools": "头脑风暴、用户调研、方案迭代"},
        {"name": "团队协作", "level": 92, "tools": "小组项目、跨专业合作、沟通协调"}
    ],
    "experiences": [
        {
            "title": "山东建筑大学工业设计专业",
            "period": "2023.09 - 至今",
            "desc": "主修课程：产品设计原理、人机工程学、设计素描、色彩构成、计算机辅助设计等"
        },
        {
            "title": "校设计协会会员",
            "period": "2023.10 - 至今",
            "desc": "参与校园设计周活动策划，组织设计作品交流分享会"
        },
        {
            "title": "班级文艺委员",
            "period": "2023.09 - 至今",
            "desc": "组织班级文化活动，协调同学参与各类校园文艺比赛"
        },
        {
            "title": "志愿者服务",
            "period": "2024.03 - 2024.06",
            "desc": "参与社区环保宣传设计，为公益活动制作宣传海报"
        }
    ],
    "contact": {
        "email": "liubojun@example.com",
        "wechat": "liubojun_design",
        "qq": "123456789"
    }
}


@app.route('/')
def home():
    return render_template_string('''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ info.name }} - 个人介绍</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://cdn.jsdelivr.net/npm/font-awesome@4.7.0/css/font-awesome.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.8/dist/chart.umd.min.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

        body {
            font-family: 'Inter', sans-serif;
            background-color: #f8fafc;
        }

        .name-animation {
            animation: fadeInUp 1.5s ease-out;
        }

        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .card-hover {
            transition: all 0.3s ease;
        }

        .card-hover:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.1), 0 8px 10px -6px rgba(59, 130, 246, 0.1);
        }

        .progress-bar {
            height: 8px;
            border-radius: 4px;
            background-color: #e2e8f0;
            overflow: hidden;
        }

        .progress-value {
            height: 100%;
            border-radius: 4px;
            background: linear-gradient(90deg, #3b82f6, #f97316);
            transition: width 1.5s ease-in-out;
        }
    </style>
</head>
<body class="text-gray-800">
    <!-- 顶部导航 -->
    <nav class="bg-white shadow-md fixed w-full z-10 transition-all duration-300" id="navbar">
        <div class="container mx-auto px-4 py-3 flex justify-between items-center">
            <a href="#" class="text-xl font-bold text-blue-600 flex items-center">
                <i class="fa fa-paint-brush mr-2"></i>
                <span>{{ info.name }}的个人空间</span>
            </a>
            <div class="hidden md:flex space-x-6">
                <a href="#about" class="hover:text-blue-600 transition-colors">关于我</a>
                <a href="#skills" class="hover:text-blue-600 transition-colors">技能特长</a>
                <a href="#experiences" class="hover:text-blue-600 transition-colors">经历</a>
                <a href="#hobbies" class="hover:text-blue-600 transition-colors">兴趣爱好</a>
                <a href="#contact" class="hover:text-blue-600 transition-colors">联系方式</a>
            </div>
            <button class="md:hidden text-gray-700" id="menu-toggle">
                <i class="fa fa-bars text-xl"></i>
            </button>
        </div>
        <!-- 移动端菜单 -->
        <div class="md:hidden hidden bg-white w-full" id="mobile-menu">
            <div class="container mx-auto px-4 py-2 flex flex-col space-y-3">
                <a href="#about" class="py-2 hover:text-blue-600 transition-colors">关于我</a>
                <a href="#skills" class="py-2 hover:text-blue-600 transition-colors">技能特长</a>
                <a href="#experiences" class="py-2 hover:text-blue-600 transition-colors">经历</a>
                <a href="#hobbies" class="py-2 hover:text-blue-600 transition-colors">兴趣爱好</a>
                <a href="#contact" class="py-2 hover:text-blue-600 transition-colors">联系方式</a>
            </div>
        </div>
    </nav>

    <!-- 英雄区域 -->
    <header class="pt-32 pb-20 bg-gradient-to-br from-blue-50 to-orange-50">
        <div class="container mx-auto px-4 text-center">
            <h1 class="name-animation text-5xl md:text-7xl font-bold mb-4">
                <span class="text-blue-600">{{ info.name }}</span>
            </h1>
            <p class="text-xl md:text-2xl text-gray-600 mb-8">
                {{ info.school }} · {{ info.major }} · {{ info.grade }}学生
            </p>
            <div class="inline-block bg-white px-6 py-3 rounded-full shadow-md">
                <p class="text-lg text-gray-700 italic">
                    "{{ info.motto }}"
                </p>
            </div>
            <div class="mt-12">
                <a href="#about" class="inline-flex items-center justify-center bg-blue-600 text-white px-6 py-3 rounded-full shadow-lg hover:bg-blue-700 transition-colors">
                    <i class="fa fa-arrow-down mr-2"></i> 了解更多
                </a>
            </div>
        </div>
    </header>

    <!-- 关于我 -->
    <section id="about" class="py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-3xl font-bold text-center mb-12 text-blue-600">
                <i class="fa fa-user-circle mr-2"></i> 关于我
            </h2>
            <div class="grid md:grid-cols-2 gap-8 items-center">
                <div class="bg-blue-50 p-8 rounded-2xl shadow-sm">
                    <h3 class="text-2xl font-semibold mb-6 text-gray-800">基本信息</h3>
                    <ul class="space-y-4">
                        <li class="flex items-center">
                            <i class="fa fa-id-card-o text-blue-600 w-8 text-xl"></i>
                            <span class="ml-4 text-lg">姓名：{{ info.name }}</span>
                        </li>
                        <li class="flex items-center">
                            <i class="fa fa-venus text-pink-500 w-8 text-xl"></i>
                            <span class="ml-4 text-lg">性别：{{ info.gender }}</span>
                        </li>
                        <li class="flex items-center">
                            <i class="fa fa-graduation-cap text-green-600 w-8 text-xl"></i>
                            <span class="ml-4 text-lg">学校：{{ info.school }}</span>
                        </li>
                        <li class="flex items-center">
                            <i class="fa fa-book text-purple-600 w-8 text-xl"></i>
                            <span class="ml-4 text-lg">专业：{{ info.major }}</span>
                        </li>
                        <li class="flex items-center">
                            <i class="fa fa-calendar text-orange-600 w-8 text-xl"></i>
                            <span class="ml-4 text-lg">年级：{{ info.grade }}</span>
                        </li>
                        <li class="flex items-center">
                            <i class="fa fa-map-marker text-red-600 w-8 text-xl"></i>
                            <span class="ml-4 text-lg">家乡：{{ info.hometown }}</span>
                        </li>
                    </ul>
                </div>
                <div>
                    <h3 class="text-2xl font-semibold mb-6 text-gray-800">个人简介</h3>
                    <p class="text-lg text-gray-700 leading-relaxed mb-6">
                        大家好！我是{{ info.name }}，一名来自{{ info.school }}的工业设计专业学生。性格阳光开朗，积极向上，
                        对生活充满热情，对设计充满热爱。
                    </p>
                    <p class="text-lg text-gray-700 leading-relaxed mb-6">
                        我喜欢在生活中发现美、创造美，擅长将创意想法转化为实际设计。
                        在校期间积极参与各类设计活动和社会实践，不断提升自己的专业能力和综合素质。
                    </p>
                    <p class="text-lg text-gray-700 leading-relaxed">
                        我相信设计不仅是美学的表达，更是解决问题的方式。未来希望能够成为一名优秀的设计师，
                        用设计为人们的生活带来更多美好改变。
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- 技能特长 -->
    <section id="skills" class="py-16 bg-gray-50">
        <div class="container mx-auto px-4">
            <h2 class="text-3xl font-bold text-center mb-12 text-blue-600">
                <i class="fa fa-star mr-2"></i> 技能特长
            </h2>
            <div class="grid md:grid-cols-2 gap-12">
                <div>
                    <h3 class="text-2xl font-semibold mb-8 text-gray-800">专业技能</h3>
                    <div class="space-y-8">
                        {% for skill in info.skills %}
                        <div>
                            <div class="flex justify-between items-center mb-2">
                                <span class="text-lg font-medium">{{ skill.name }}</span>
                                <span class="text-gray-600">{{ skill.level }}%</span>
                            </div>
                            <div class="progress-bar">
                                <div class="progress-value" style="width: {{ skill.level }}%"></div>
                            </div>
                            <p class="text-gray-600 mt-2">{{ skill.tools }}</p>
                        </div>
                        {% endfor %}
                    </div>
                </div>
                <div class="bg-white p-8 rounded-2xl shadow-sm">
                    <h3 class="text-2xl font-semibold mb-6 text-gray-800">技能雷达图</h3>
                    <div class="h-80">
                        <canvas id="skillsChart"></canvas>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- 经历 -->
    <section id="experiences" class="py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-3xl font-bold text-center mb-12 text-blue-600">
                <i class="fa fa-history mr-2"></i> 学习与实践经历
            </h2>
            <div class="max-w-3xl mx-auto">
                {% for exp in info.experiences %}
                <div class="card-hover bg-blue-50 p-6 rounded-xl mb-6 shadow-sm">
                    <div class="flex flex-col md:flex-row md:items-center justify-between mb-3">
                        <h3 class="text-xl font-semibold text-gray-800">{{ exp.title }}</h3>
                        <span class="text-blue-600 font-medium mt-2 md:mt-0">{{ exp.period }}</span>
                    </div>
                    <p class="text-gray-700">{{ exp.desc }}</p>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <!-- 兴趣爱好 -->
    <section id="hobbies" class="py-16 bg-gray-50">
        <div class="container mx-auto px-4">
            <h2 class="text-3xl font-bold text-center mb-12 text-blue-600">
                <i class="fa fa-heart mr-2"></i> 兴趣爱好
            </h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {% for hobby in info.interests %}
                <div class="card-hover bg-white p-6 rounded-xl shadow-sm">
                    <div class="text-3xl text-blue-600 mb-4">
                        {% if hobby.name == "设计创作" %}
                        <i class="fa fa-paint-brush"></i>
                        {% elif hobby.name == "艺术活动" %}
                        <i class="fa fa-paint-brush"></i>
                        {% elif hobby.name == "户外运动" %}
                        <i class="fa fa-tree"></i>
                        {% elif hobby.name == "社会实践" %}
                        <i class="fa fa-users"></i>
                        {% elif hobby.name == "技能学习" %}
                        <i class="fa fa-laptop"></i>
                        {% endif %}
                    </div>
                    <h3 class="text-xl font-semibold mb-3 text-gray-800">{{ hobby.name }}</h3>
                    <p class="text-gray-700">{{ hobby.desc }}</p>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <!-- 联系方式 -->
    <section id="contact" class="py-16 bg-white">
        <div class="container mx-auto px-4">
            <h2 class="text-3xl font-bold text-center mb-12 text-blue-600">
                <i class="fa fa-envelope mr-2"></i> 联系方式
            </h2>
            <div class="max-w-2xl mx-auto bg-blue-50 p-8 rounded-2xl shadow-sm">
                <div class="grid md:grid-cols-2 gap-8">
                    <div class="space-y-6">
                        <div class="flex items-center">
                            <div class="bg-blue-600 text-white w-12 h-12 rounded-full flex items-center justify-center text-xl mr-4">
                                <i class="fa fa-envelope"></i>
                            </div>
                            <div>
                                <h3 class="font-semibold text-lg">电子邮箱</h3>
                                <p class="text-gray-700">{{ info.contact.email }}</p>
                            </div>
                        </div>
                        <div class="flex items-center">
                            <div class="bg-green-600 text-white w-12 h-12 rounded-full flex items-center justify-center text-xl mr-4">
                                <i class="fa fa-weixin"></i>
                            </div>
                            <div>
                                <h3 class="font-semibold text-lg">微信</h3>
                                <p class="text-gray-700">{{ info.contact.wechat }}</p>
                            </div>
                        </div>
                        <div class="flex items-center">
                            <div class="bg-blue-400 text-white w-12 h-12 rounded-full flex items-center justify-center text-xl mr-4">
                                <i class="fa fa-qq"></i>
                            </div>
                            <div>
                                <h3 class="font-semibold text-lg">QQ</h3>
                                <p class="text-gray-700">{{ info.contact.qq }}</p>
                            </div>
                        </div>
                    </div>
                    <div class="flex items-center justify-center">
                        <div class="bg-white p-4 rounded-xl shadow-md">
                            <p class="text-center text-gray-700 mb-2">扫码添加微信</p>
                            <div class="w-48 h-48 bg-gray-200 flex items-center justify-center rounded-lg">
                                <i class="fa fa-qrcode text-5xl text-gray-400"></i>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- 页脚 -->
    <footer class="bg-blue-600 text-white py-8">
        <div class="container mx-auto px-4 text-center">
            <h3 class="text-2xl font-bold mb-4">{{ info.name }}的个人网站</h3>
            <p class="text-blue-100 mb-6">阳光开朗 · 热爱设计 · 积极向上</p>
            <div class="flex justify-center space-x-6 mb-6">
                <a href="#" class="text-white hover:text-blue-200 transition-colors text-xl">
                    <i class="fa fa-weibo"></i>
                </a>
                <a href="#" class="text-white hover:text-blue-200 transition-colors text-xl">
                    <i class="fa fa-weixin"></i>
                </a>
                <a href="#" class="text-white hover:text-blue-200 transition-colors text-xl">
                    <i class="fa fa-github"></i>
                </a>
                <a href="#" class="text-white hover:text-blue-200 transition-colors text-xl">
                    <i class="fa fa-behance"></i>
                </a>
            </div>
            <p class="text-blue-200 text-sm">© 2025 {{ info.name }}. All rights reserved.</p>
        </div>
    </footer>

    <script>
        // 移动端菜单切换
        document.getElementById('menu-toggle').addEventListener('click', function() {
            const mobileMenu = document.getElementById('mobile-menu');
            mobileMenu.classList.toggle('hidden');
        });

        // 导航栏滚动效果
        window.addEventListener('scroll', function() {
            const navbar = document.getElementById('navbar');
            if (window.scrollY > 50) {
                navbar.classList.add('py-2');
                navbar.classList.remove('py-3');
                navbar.classList.add('bg-white/95');
                navbar.classList.add('backdrop-blur-sm');
            } else {
                navbar.classList.add('py-3');
                navbar.classList.remove('py-2');
                navbar.classList.remove('bg-white/95');
                navbar.classList.remove('backdrop-blur-sm');
            }
        });

        // 平滑滚动
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const targetId = this.getAttribute('href');
                const targetElement = document.querySelector(targetId);
                if (targetElement) {
                    window.scrollTo({
                        top: targetElement.offsetTop - 80,
                        behavior: 'smooth'
                    });
                    // 关闭移动端菜单
                    document.getElementById('mobile-menu').classList.add('hidden');
                }
            });
        });

        // 技能雷达图
        window.addEventListener('load', function() {
            const ctx = document.getElementById('skillsChart').getContext('2d');
            const skills = {{ info.skills|tojson }};
            const labels = skills.map(skill => skill.name);
            const data = skills.map(skill => skill.level);

            new Chart(ctx, {
                type: 'radar',
                data: {
                    labels: labels,
                    datasets: [{
                        label: '技能水平',
                        data: data,
                        backgroundColor: 'rgba(59, 130, 246, 0.2)',
                        borderColor: 'rgba(59, 130, 246, 1)',
                        pointBackgroundColor: 'rgba(59, 130, 246, 1)',
                        pointBorderColor: '#fff',
                        pointHoverBackgroundColor: '#fff',
                        pointHoverBorderColor: 'rgba(59, 130, 246, 1)'
                    }]
                },
                options: {
                    scales: {
                        r: {
                            beginAtZero: true,
                            max: 100,
                            ticks: {
                                stepSize: 20
                            }
                        }
                    },
                    plugins: {
                        legend: {
                            display: false
                        }
                    }
                }
            });
        });

        // 进度条动画
        const observerOptions = {
            threshold: 0.1
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const progressBars = entry.target.querySelectorAll('.progress-value');
                    progressBars.forEach(bar => {
                        const width = bar.style.width;
                        bar.style.width = '0';
                        setTimeout(() => {
                            bar.style.width = width;
                        }, 100);
                    });
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);

        const skillsSection = document.getElementById('skills');
        if (skillsSection) {
            observer.observe(skillsSection);
        }
    </script>
</body>
</html>
''', info=personal_info)


if __name__ == '__main__':
    app.run(debug=True)