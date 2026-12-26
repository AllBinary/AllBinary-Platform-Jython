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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.displayable.canvas.BasicMenuInputProcessor import BasicMenuInputProcessor


@java_inherited_overloads
class DemoCanvasBasicStartInputProcessor(BasicMenuInputProcessor):
    

    @java_hints(gameKeyEventList="BasicArrayList", gameCanvas="RunnableCanvas")
    def __init__(self, gameKeyEventList, gameCanvas):
        from ab.org.allbinary.canvas.RunnableCanvas import RunnableCanvas
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(DemoCanvasBasicStartInputProcessor, self).__init__(gameKeyEventList, -1, gameCanvas)
    

    # throws Exception
    def processInputList(self):
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        list_ = self.getGameKeyEventList()
        size = list_.size()
        gameKeyEvent = None
        for index in range(0, size):
            gameKeyEvent = list_.objectArray[index]
            self.logUtil.putF(unicode(StringMaker().append("Start GameKey: ").append(StringUtil.getInstance().toString(gameKeyEvent))), self, GameInputStrings.getInstance().PROCESS_INPUT)
        self.getCanvas().getCustomCommandListener().commandAction(GameCommandsFactory.getInstance().START_COMMAND, NullCanvas.NULL_CANVAS)
        return size
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from org.allbinary.canvas.RunnableCanvas import RunnableCanvas
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList


