# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2026 AllBinary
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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class InitGameProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("gameCanvas", None)

    def _init_fields(self):
        if "gameCanvas" not in vars(self): self.gameCanvas = None
    

    def __init__(self, gameCanvas):
        InitGameProcessor._java_defaults(self)
        super(InitGameProcessor, self).__init__()
        InitGameProcessor._init_fields(self)
        self.gameCanvas = gameCanvas
    

    # throws Exception
    def process(self):
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        if java_predicate(ProgressCanvasFactory.getInstance(), "isInGame"):
            self.gameCanvas.setProcessGameProcessorInit()
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


