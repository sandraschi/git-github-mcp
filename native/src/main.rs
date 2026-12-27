#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]
mod backend;
use backend::{BackendProcess, spawn_backend, stop_managed_child};
use tauri::{Emitter, Manager};

/// The "Restart Backend" button in the sidebar.
#[tauri::command(async)]
fn start_backend(app: tauri::AppHandle) -> Result<String, String> {
    spawn_backend(app.clone(), app.state::<BackendProcess>().inner())
}

fn main() {
    tauri::Builder::default()
        .plugin(tauri_plugin_shell::init())
        .plugin(tauri_plugin_fs::init())
        .plugin(tauri_plugin_process::init())
        .plugin(tauri_plugin_dialog::init())
        .manage(BackendProcess(std::sync::Mutex::new(None)))
        .invoke_handler(tauri::generate_handler![start_backend])
        .setup(|app| {
            let handle = app.handle().clone();
            if let Err(e) = spawn_backend(handle.clone(), app.state::<BackendProcess>().inner()) {
                eprintln!("Backend error: {e}");
                let _ = handle.emit("backend-status", format!("error: {e}"));
            }
            Ok(())
        })
        .build(tauri::generate_context!())
        .expect("error building tauri application")
        .run(|app, event| {
            if let tauri::RunEvent::Exit | tauri::RunEvent::ExitRequested { .. } = event {
                stop_managed_child(app.state::<BackendProcess>().inner());
            }
        });
}
