import sqlite3
import pandas as pd
import os

# ================= 1. 配置区域 (Configuration) =================
# 请确保这是你数据库文件的真实绝对路径
DB_PATH = r"D:/RiboMotif-SF/database/RiboMotif-SF.db"

# 输出文件名称 (CSV格式)
OUTPUT_FILE = "human_eclip_loop_motifs_dedup.csv"

def export_clean_data():
    print(f"🚀 Starting Database Query Process...")
    print(f"📂 Database Path: {DB_PATH}")

    # 1. 检查数据库文件是否存在
    if not os.path.exists(DB_PATH):
        print(f"❌ Error: Database file not found!")
        return

    conn = None
    try:
        # 2. 连接数据库
        conn = sqlite3.connect(DB_PATH)
        
        # 3. 编写 SQL 查询
        # 注意：这里我们使用之前的正确列名 (match_start, match_end)
        # 筛选逻辑：Homo sapiens + 有环(包含点号) + eCLIP实验
        sql_query = """
        SELECT 
            m.motif_id, 
            m.motif_seq, 
            f.experiment_type, 
            f.gene_name,
            p.pdb_id, 
            p.chain_id, 
            p.match_start,    
            p.match_end,      
            p.matched_dbn
        FROM motifs m
        JOIN pdb_structures p ON m.motif_id = p.motif_id
        JOIN functional_annotations f ON m.motif_id = f.motif_id
        WHERE f.organism = 'Homo sapiens' 
          AND p.matched_dbn LIKE '%(....)%'          -- 结构中必须包含点号(....)，即Loop
          AND f.experiment_type LIKE '%eCLIP%'  -- 仅筛选 eCLIP 数据
        """
        
        print("⏳ Executing SQL query... (Fetching data)")
        
        # 4. 获取数据到 DataFrame
        df = pd.read_sql_query(sql_query, conn)
        
        # 5. 检查是否查到数据
        if df.empty:
            print("⚠️ Query finished successfully, but no records matched your criteria.")
            return

        raw_count = len(df)
        print(f"📊 Raw records fetched: {raw_count:,}")

        # 6. 核心步骤：去重 (Deduplication)
        # drop_duplicates() 默认行为就是：如果两行所有列的值都一样，则只保留一行
        df_clean = df.drop_duplicates()
        
        clean_count = len(df_clean)
        duplicates_removed = raw_count - clean_count
        
        print(f"✂️ Deduplication: Removed {duplicates_removed:,} duplicate rows.")
        print(f"✅ Final unique records:   {clean_count:,}")

        # 7. 保存为 CSV
        # index=False: 不保存行号
        # sep=',': 使用逗号分隔，Excel 打开即自动分列
        print(f"💾 Saving to file: {OUTPUT_FILE} ...")
        df_clean.to_csv(OUTPUT_FILE, index=False, sep=',')
        
        print("🎉 Done! The file is ready for use.")

    except Exception as e:
        print(f"❌ An error occurred: {e}")
        import traceback
        traceback.print_exc()

    finally:
        # 8. 关闭连接
        if conn:
            conn.close()
            print("🔌 Database connection closed.")

if __name__ == "__main__":
    export_clean_data()