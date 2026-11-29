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
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class StartIntermissionProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("WAIT", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "gameCanvas" not in vars(self): self.gameCanvas = None
        self.WAIT = 5000
    

    def __init__(self, gameCanvas):
        StartIntermissionProcessor._java_defaults(self)
        super(StartIntermissionProcessor, self).__init__()
        StartIntermissionProcessor._init_fields(self)
        self.gameCanvas = gameCanvas
    

    # throws Exception
    def process(self):
        if self.gameCanvas.getStartIntermissionInterface().getTimeDelayHelper().isElapsedTNT(self.WAIT):
            self.logUtil.putF("Intermission End", self, self.commonStrings.PROCESS)
            self.gameCanvas.getStartIntermissionInterface().setEnabled(False)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


