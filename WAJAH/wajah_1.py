import os
import shutil
from pathlib import Path

def merge_train_test_folders():
    """
    Menggabungkan folder train dan test menjadi satu folder merged.
    """
    
    print("=" * 70)
    print("MERGE TRAIN + TEST DATA")
    print("=" * 70)
    
    # Path
    source_path = Path('data_wajah_gambar_clean')
    merged_path = Path('data_wajah_gambar_merged')
    
    # Cek apakah folder source ada
    if not source_path.exists():
        print(f"\n❌ Error: Folder '{source_path}' tidak ditemukan!")
        return
    
    # Buat folder merged (hapus dulu jika sudah ada)
    if merged_path.exists():
        print(f"\n⚠️  Folder '{merged_path}' sudah ada, menghapus...")
        shutil.rmtree(merged_path)
    
    merged_path.mkdir(exist_ok=True)
    print(f"✓ Folder '{merged_path}' dibuat\n")
    
    # Daftar semua label dari folder train
    train_path = source_path / 'train'
    
    if not train_path.exists():
        print(f"\n❌ Error: Folder '{train_path}' tidak ditemukan!")
        return
    
    labels = sorted([d.name for d in train_path.iterdir() if d.is_dir()])
    
    print(f"📋 Labels yang ditemukan: {labels}\n")
    print("-" * 70)
    
    # Summary counters
    total_summary = {}
    
    # Untuk setiap label
    for label in labels:
        print(f"\n📁 Processing: {label}")
        print("-" * 70)
        
        # Buat folder untuk label di merged
        label_merged_path = merged_path / label
        label_merged_path.mkdir(exist_ok=True)
        
        label_total = 0
        
        # Gabungkan dari train dan test
        for split in ['train', 'test']:
            source_label_path = source_path / split / label
            
            if source_label_path.exists():
                files = [f for f in source_label_path.glob('*') if f.is_file()]
                
                # Copy setiap file dengan prefix
                copied = 0
                for file in files:
                    try:
                        # Tambahkan prefix split name untuk menghindari konflik
                        dest_file = label_merged_path / f"{split}_{file.name}"
                        shutil.copy2(str(file), str(dest_file))
                        label_total += 1
                        copied += 1
                    except Exception as e:
                        print(f"  ⚠️  Error copying {file.name}: {e}")
                        continue
                
                print(f"  {split:5s}: {copied:5d} files copied (dari {len(files)} files)")
            else:
                print(f"  {split:5s}: ⚠️  Folder tidak ditemukan")
        
        total_summary[label] = label_total
        print(f"  {'TOTAL':5s}: {label_total:5d} files")
    
    # Tampilkan summary akhir
    print("\n" + "=" * 70)
    print("📊 SUMMARY HASIL MERGE")
    print("=" * 70)
    
    for label in labels:
        count = total_summary.get(label, 0)
        print(f"  {label:15s}: {count:5d} files")
    
    total_all = sum(total_summary.values())
    print("-" * 70)
    print(f"  {'TOTAL':15s}: {total_all:5d} files")
    
    print("\n" + "=" * 70)
    print(f"✅ MERGE COMPLETED!")
    print(f"📂 Data tersimpan di: {merged_path.absolute()}")
    print("=" * 70)


def verify_merged_folder():
    """
    Verifikasi struktur folder merged.
    """
    
    print("\n" + "=" * 70)
    print("🔍 VERIFIKASI FOLDER MERGED")
    print("=" * 70)
    
    merged_path = Path('data_wajah_gambar_merged')
    
    if not merged_path.exists():
        print(f"\n❌ Folder '{merged_path}' belum ada!")
        print("Jalankan fungsi merge_train_test_folders() terlebih dahulu.")
        return
    
    print(f"\n📂 Struktur folder: {merged_path}\n")
    print("-" * 70)
    
    total_files = 0
    
    for label_folder in sorted(merged_path.iterdir()):
        if label_folder.is_dir():
            file_count = len([f for f in label_folder.glob('*') if f.is_file()])
            print(f"  {label_folder.name:15s}: {file_count:5d} files")
            total_files += file_count
    
    print("-" * 70)
    print(f"  {'TOTAL':15s}: {total_files:5d} files")
    print("=" * 70)


if __name__ == "__main__":
    # Jalankan merge
    merge_train_test_folders()
    
    # Verifikasi hasil
    verify_merged_folder()
