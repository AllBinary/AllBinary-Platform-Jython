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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable


@java_inherited_overloads
class DemoGameRunnable(GameRunnable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("demoCanvas", None)
        vars(self).setdefault("gameTickTimeDelayHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        self.logUtil = LogUtil.getInstance()
        if "demoCanvas" not in vars(self): self.demoCanvas = None
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
    

    @java_hints(demoCanvas="DemoCanvas")
    def __init__(self, demoCanvas):
        DemoGameRunnable._java_defaults(self)
        super(DemoGameRunnable, self).__init__()
        DemoGameRunnable._init_fields(self)
        self.demoCanvas = demoCanvas
    

    def run(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.demoCanvas.getLoopTimeHelperP().setStartTime(self.gameTickTimeDelayHelper.setStartTime())
            self.demoCanvas.processGame()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    

    # throws Exception
    def processLoopSleep(self):
        self.demoCanvas.processLoopSleep()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory


