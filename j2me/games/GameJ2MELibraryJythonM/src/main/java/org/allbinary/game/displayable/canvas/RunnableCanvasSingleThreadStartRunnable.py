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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable


@java_inherited_overloads
class RunnableCanvasSingleThreadStartRunnable(GameRunnable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("runnableCanvas", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "runnableCanvas" not in vars(self): self.runnableCanvas = None
    

    def __init__(self, demoCanvas):
        RunnableCanvasSingleThreadStartRunnable._java_defaults(self)
        from ab.org.allbinary.canvas.RunnableCanvas import RunnableCanvas
        super(RunnableCanvasSingleThreadStartRunnable, self).__init__()
        RunnableCanvasSingleThreadStartRunnable._init_fields(self)
        self.runnableCanvas = demoCanvas
    

    def run(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.runnableCanvas.run()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    

    # throws Exception
    def processLoopSleep(self):
        self.runnableCanvas.processLoopSleep()
# from org.allbinary.canvas.RunnableCanvas import RunnableCanvas
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


