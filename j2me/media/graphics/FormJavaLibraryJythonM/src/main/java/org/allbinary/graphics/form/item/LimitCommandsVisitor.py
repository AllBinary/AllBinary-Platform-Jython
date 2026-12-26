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
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.visitor.Visitor import Visitor


@java_inherited_overloads
class LimitCommandsVisitor(Visitor):
    def _java_defaults(self):
        vars(self).setdefault("isNotSmallDisplay", False)

    def _init_fields(self):
        if "isNotSmallDisplay" not in vars(self): self.isNotSmallDisplay = False
    

    def __init__(self):
        LimitCommandsVisitor._java_defaults(self)
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.form.ScreenInfo import ScreenInfo
        super(LimitCommandsVisitor, self).__init__()
        LimitCommandsVisitor._init_fields(self)
        displayInfo = DisplayInfoSingleton.getInstance()
        self.isNotSmallDisplay = (java_predicate(displayInfo, "isPortrait") and displayInfo.getLastHeight() > ScreenInfo.getInstance().SMALL_WIDTH) or (not (java_predicate(displayInfo, "isPortrait")) and displayInfo.getLastHeight() > ScreenInfo.getInstance().SMALL_HEIGHT)
    

    @java_hints(anyType="object")
    def visit(self, anyType):
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        command = anyType
        booleanFactory = BooleanFactory.getInstance()
        if self.isNotSmallDisplay or command.getPriority() == 1 or command is GameCommandsFactory.getInstance().EXIT_COMMAND or command is GameCommandsFactory.getInstance().EXIT_WITHOUT_PROGRESS_COMMAND:
            return booleanFactory.TRUE
        else:
            return booleanFactory.FALSE
# from javax.microedition.lcdui.Command import Command
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.form.ScreenInfo import ScreenInfo
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory


