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
# package org.allbinary.game.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm


@java_inherited_overloads
class SaveGameForm(CommandForm):
    FORM = None
    def _java_defaults(self):
        vars(self).setdefault("meUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        self.meUtil = MIDPUtil.getInstance()
    

    # throws Exception
    @staticmethod
    @java_hints(commandListener="CommandListener", title="str", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def createForm(commandListener, title, backgrounBasicColor, foregroundBasicColor):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        SaveGameForm.FORM = SaveGameForm(commandListener, title, backgrounBasicColor, foregroundBasicColor)
        return SaveGameForm.FORM
    

    @staticmethod
    def getInstance():
        return SaveGameForm.FORM
    

    @java_hints(commandListener="CommandListener", title="str", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, commandListener, title, backgrounBasicColor, foregroundBasicColor):
        SaveGameForm._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.javax.microedition.lcdui.TextField import TextField
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
        super(SaveGameForm, self).__init__(commandListener, title, backgrounBasicColor, foregroundBasicColor)
        SaveGameForm._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        timeString = unicode(ABSystemWrapper.getInstance().currentTimeMillis())
        self.meUtil.appendItem(self, TextField("Name: ", timeString, 30, TextField.ANY))
        self.initCommands(commandListener)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        gameCommandsFactory = GameCommandsFactory.getInstance()
        self.removeAllCommands()
        self.addCommand(gameCommandsFactory.SAVE)
        self.addCommand(gameCommandsFactory.CLOSE_AND_SHOW_GAME_CANVAS)
        self.setCommandListener(cmdListener)
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.TextField import TextField
# from org.allbinary.MIDPUtil import MIDPUtil
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper


def _SaveGameForm_FORM():
    return CommandForm.getNullCommandForm()

lazy_static(SaveGameForm, "FORM", _SaveGameForm_FORM)

