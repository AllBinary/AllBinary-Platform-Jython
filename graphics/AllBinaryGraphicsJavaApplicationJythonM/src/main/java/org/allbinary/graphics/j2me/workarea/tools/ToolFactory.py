# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.graphics.j2me.workarea.tools

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ToolFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.selectedTool = None
        self.tool = None
        self.SELECTED_LABEL = "Selected: "

    def __init__(self):
        ToolFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ToolFactory.instance
    

    @java_hints(tool="str")
    def setSelectedTool(self, tool):
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        try:
            StatusFactory.getInstance().setStatus((self.SELECTED_LABEL if self.SELECTED_LABEL is not None else "null") + (tool if tool is not None else "null"))
            self.tool = tool
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "setSelectionTool", e)
    

    def getSelectedToolFactory(self):
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemFactory import GraphicItemFactory
        from ab.org.allbinary.graphics.j2me.StatusFactory import StatusFactory
        StatusFactory.getInstance().setStatus("Tool In Use: " + (self.tool if self.tool is not None else "null"))
        if self.tool is not None:
            self.selectedTool = GraphicItemFactory.getInstance().getInstance(self.tool)
            self.logUtil.putF("New Tool: " + java_str(self.selectedTool), self, "getSelectedToolFactory")
            return self.selectedTool
        else:
            return None
# from org.allbinary.graphics.j2me.StatusFactory import StatusFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ToolFactory_instance():
    return ToolFactory()

lazy_static(ToolFactory, "instance", _ToolFactory_instance)

