import globalPluginHandler, ui
class GlobalPlugin(globalPluginHandler.GlobalPlugin):
 def script_info(self,gesture): ui.message("Classic Voices prototype")
 __gestures={"kb:NVDA+alt+c":"script_info"}
