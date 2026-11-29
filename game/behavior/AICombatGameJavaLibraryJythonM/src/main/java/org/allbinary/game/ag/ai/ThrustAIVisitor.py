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
# package org.allbinary.game.ag.ai

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.visitor.Visitor import Visitor


@java_inherited_overloads
class ThrustAIVisitor(Visitor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("TRUE", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        self.logUtil = LogUtil.getInstance()
        self.TRUE = BooleanFactory.getInstance().TRUE
    

    def __init__(self):
        ThrustAIVisitor._java_defaults(self)
        super(ThrustAIVisitor, self).__init__()
        ThrustAIVisitor._init_fields(self)
    

    def visit(self, anyType):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.ai.BasicAI import BasicAI
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            basicAI = anyType
            basicAI.processKeyAI(Canvas.UP)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.VISIT, e)
        return self.TRUE
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.ai.BasicAI import BasicAI
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.string.CommonStrings import CommonStrings


