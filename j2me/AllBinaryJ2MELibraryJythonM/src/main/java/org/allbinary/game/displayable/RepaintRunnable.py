# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.thread.ARunnable import ARunnable


@java_inherited_overloads
class RepaintRunnable(ARunnable):
    def _java_defaults(self):
        vars(self).setdefault("canvas", None)

    def _init_fields(self):
        if "canvas" not in vars(self): self.canvas = None
    

    @java_hints(canvas="Canvas")
    def __init__(self, canvas):
        RepaintRunnable._java_defaults(self)
        from ab.javax.microedition.lcdui.Canvas import Canvas
        super(RepaintRunnable, self).__init__()
        RepaintRunnable._init_fields(self)
        self.canvas = canvas
    

    def run(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.canvas.repaint()
            DisplayInfoSingleton.getInstance().process()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            logUtil = LogUtil.getInstance()
            logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


