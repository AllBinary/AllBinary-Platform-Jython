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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm


@java_inherited_overloads
class InGameOptionsForm(CommandForm):
    DISPLAY = None
    SAVE = None
    DEFAULT = None
    

    @java_hints(commandListener="CommandListener", title="str", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, commandListener, title, backgrounBasicColor, foregroundBasicColor):
        from ab.javax.microedition.lcdui.Choice import Choice
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.configuration.feature.GameFeatureFormUtil import GameFeatureFormUtil
        from ab.org.allbinary.game.configuration.feature.InGameFeatureChoiceGroups import InGameFeatureChoiceGroups
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(InGameOptionsForm, self).__init__(commandListener, title, backgrounBasicColor, foregroundBasicColor)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        gameFeatureFormUtil = GameFeatureFormUtil.getInstance()
        gameFeatureFormUtil.addChoiceGroup(self, InGameFeatureChoiceGroups.getExclusiveInstance().get(), Choice.EXCLUSIVE)
        gameFeatureFormUtil.addChoiceGroup(self, InGameFeatureChoiceGroups.getMultipleInstance().get(), Choice.MULTIPLE)
        self.initCommands(commandListener)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        self.removeAllCommands()
        self.addCommand(GameCommandsFactory.getInstance().CLOSE_AND_SHOW_GAME_CANVAS)
        self.addCommand(InGameOptionsForm.DEFAULT)
        self.setCommandListener(cmdListener)
# from javax.microedition.lcdui.Choice import Choice
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.feature.GameFeatureFormUtil import GameFeatureFormUtil
# from org.allbinary.game.configuration.feature.InGameFeatureChoiceGroups import InGameFeatureChoiceGroups
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.string.StringUtil import StringUtil


def _InGameOptionsForm_DISPLAY():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Options In Game", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

lazy_static(InGameOptionsForm, "DISPLAY", _InGameOptionsForm_DISPLAY)

def _InGameOptionsForm_SAVE():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Save", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

lazy_static(InGameOptionsForm, "SAVE", _InGameOptionsForm_SAVE)

def _InGameOptionsForm_DEFAULT():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Default", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

lazy_static(InGameOptionsForm, "DEFAULT", _InGameOptionsForm_DEFAULT)

