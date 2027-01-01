# Retail Enterprise Simulation Platform
## Project Charter v0.2

**Project Status:** Initiation / Baseline Draft  
**Project Model:** Individual Development + AI-assisted Engineering  
**Development Approach:** Iterative & Incremental  
**Initial Target:** Single Legal Entity, Headquarters + 2–3 Stores

---

## 1. Project Background

业财一体化是各类企业在经营管理中持续追求的目标。即使是中小型企业，也存在将业务运营、财务核算、内部控制和经营分析连接起来的实际需求。

此前开发的 Python 沙盒主要从系统运维、开发和测试管理人员的角度出发，重点验证基础功能、业务规则和技术逻辑。虽然已经涉及储值卡合同负债、预收款转收入、退款冲销、SLA 科目映射、RBAC 和审计追溯等内容，但与一线业务及财务人员的实际操作场景仍存在差距。

本项目旨在将原有技术验证型沙盒升级为具有企业应用形态的零售集团业务与财务管理模拟平台。

## 2. Project Objectives

### 2.1 Product Objective

建设一个可操作、可追溯、支持多组织和多角色协作的小型零售企业业财管理平台。

从单一法律实体、多门店的日常经营和财务处理出发，逐步实现采购、库存、销售、财务核算、月末关账及内部审计等业务流程。

### 2.2 Capability Objective

通过完整的项目实施过程，实践和提升以下能力：

- Business Analysis & Process Design
- Enterprise Architecture & Solution Design
- Full-stack Application Development
- Data Modeling & Integration
- Testing & Quality Engineering
- Security & Access Control
- Project Management & Delivery
- Internal Control & Audit Design

项目交付的软件产品是可见成果；从需求分析到系统落地的端到端工程实践，是本项目更长期的能力目标。

## 3. Project Scope

### 3.1 Initial Organizational Scope

- 一个独立法律实体（Legal Entity）。
- 一个总部管理组织。
- 2–3 家零售门店。
- 多层组织结构及利润中心管理。
- 多名预设用户，通过不同账号模拟岗位操作。
- 角色权限与组织数据访问范围分离管理。

### 3.2 Initial Business Scope

**Procurement & Inventory**
- 供应商资料管理。
- 采购申请及审批。
- 采购订单。
- 收货确认。
- 库存记录及库存调拨（基础版本）。

**Retail Operations**
- 门店销售。
- 退货及退款。
- POS 日结。
- 门店经营数据查询。

**Finance Operations**
- 应付账款及供应商发票处理（基础版本）。
- 业务事件与会计分录映射。
- 总账凭证审核和过账。
- 门店与总部财务查询。
- 账务对账及月末关账。

**Internal Control & Audit**
- 角色权限控制。
- 关键业务审批。
- 职责分离（Segregation of Duties）。
- 操作日志及业务追溯。
- 审计查询、抽样、取证和发现记录。

### 3.3 Future Scope

以下功能不作为第一阶段的强制交付要求：

- 多法律实体及跨法人核算。
- 集团内部交易及往来对账。
- 内部交易抵消和集团合并报表。
- 完整税务申报及税务系统集成。
- 高级库存估值和复杂成本核算。
- AI 自主执行财务过账或审计判断。

### 3.4 Out of Scope

- 连接真实企业生产系统。
- 使用真实员工、供应商或客户敏感数据。
- 真实银行支付及资金交易。
- 生产级 ERP 替代。
- 面向公网的商业化部署。

## 4. Key Stakeholders

| Stakeholder | Main Responsibility |
|---|---|
| Group Management | 集团经营监督与管理决策 |
| Store Manager | 门店运营与业务审批 |
| Procurement Staff | 采购申请及采购订单处理 |
| Receiving Staff | 到货及收货确认 |
| Store Accountant | 门店日常账务及对账 |
| AP Accountant | 应付账款处理 |
| GL Accountant | 总账、凭证审核及过账 |
| Finance Director | 财务监督及月末关账 |
| Internal Control | 内部控制设计与检查 |
| Internal Auditor | 独立审计及审计报告 |
| Tax Advisor | 税务合规咨询 |

供应商作为外部业务参与方纳入业务流程；税务顾问作为外部或内部合规参与角色，不要求第一阶段实现完整的独立系统账号。

## 5. Expected Deliverables

### Product Deliverables
- 可运行的 Web Application。
- 企业组织、门店及用户管理。
- 多角色业务操作界面。
- 采购、库存、销售和财务处理流程。
- 基础审批、凭证及月末关账功能。
- 审计查询及追溯能力。

### Business & Control Deliverables
- 业务流程图。
- 业务规则说明。
- Business Process & Control Matrix。
- 业务测试场景及测试结果。
- 模拟月度财务记录。
- 月末关账记录。
- 独立审计工作底稿及审计报告。

### Engineering Deliverables
- 系统架构文档。
- 数据模型和 API 设计。
- 开发环境及部署配置。
- 自动化测试。
- CI/CD 工作流。
- 技术问题及解决记录。

### Project Management Deliverables
- Project Charter。
- WBS 和工作量估算。
- Master Schedule。
- Plan vs Actual。
- Issue Log。
- Risk Register。
- Decision Log。
- Change Log。
- 阶段性复盘报告。

## 6. Success Criteria

### Business Usability
- 不同岗位能够使用各自账号完成对应业务操作。
- 能够模拟总部与至少两家门店的协作。
- 核心业务单据具有明确的状态和处理责任。

### Financial Integrity
- 业务事件能够形成相应财务记录。
- 会计分录满足借贷平衡要求。
- 业务单据、财务凭证和总账记录可以相互追溯。
- 能够完成模拟会计期间的基础对账和关账。

### Internal Control
- 关键操作受到后端权限控制。
- 用户只能访问授权组织范围内的数据。
- 关键业务操作具备审批或复核机制。
- 重要操作保留完整审计轨迹。

### Auditability
- 审计人员能够以独立角色执行查询。
- 能够从财务记录追溯到底层业务单据。
- 能够记录审计程序、证据、发现和结论。

### Engineering Delivery
- 开发环境可重复建立。
- 前端、后端和数据库能够协同运行。
- 核心自动化测试能够执行。
- 代码、配置和项目文档有版本管理。
- 能够展示完整的开发和交付过程。

## 7. Constraints & Assumptions

- 由一名主要开发人员独立推进。
- 每天保证至少 2–3 小时投入。
- AI 工具作为开发、分析和验证辅助，不替代关键业务判断。
- 优先采用 GitHub Codespaces 作为开发环境，个人电脑作为备用环境。
- 工作电脑可能受到企业 IT 管理策略限制。
- 使用具有业务逻辑一致性的合成数据。
- 初期控制预算，按阶段成果决定是否增加投入。
- 财务和税务规则需要通过可靠资料及实务人员进行验证。
- 不将 AI 生成的规则直接视为权威业务依据。

## 8. Project Approach

采用 Iterative & Incremental Development。

| Period | Main Objective | Expected Milestone |
|---|---|---|
| Week 1 | Foundation & MVP | 基础架构及首个端到端业务流程 |
| Week 2 | Business Validation | 核心业务和财务逻辑验证 |
| Week 3 | User Review & Audit | 财务实务人员观摩及审计模拟 |
| Week 4 | Stabilization & Replanning | 阶段复盘及下一阶段计划 |

每周根据实际工作量、问题和用户反馈调整计划。

## 9. Initial Project Principles

1. Business Process First：先理解业务责任和流程，再设计系统功能。
2. Auditability by Design：审计追溯和关键控制从架构初期纳入。
3. Security by Design：权限和职责分离不能依赖前端隐藏。
4. Incremental Delivery：以可运行的业务切片逐步扩展。
5. Controlled Complexity：不为技术复杂度而引入不必要的架构。
6. Human-in-the-loop：AI 辅助分析和执行，关键业务判断由人确认。
7. Evidence-based Validation：系统设计和财务规则需要测试与实务验证。

---

**Baseline Note:**  
本文件为 Project Charter v0.2。第一阶段详细工作范围、工作量、技术架构和里程碑将在 WBS、Architecture Baseline 及后续评审中进一步细化。重大范围变化需要记录并评估其对时间、成本和交付的影响。# Project Charter
