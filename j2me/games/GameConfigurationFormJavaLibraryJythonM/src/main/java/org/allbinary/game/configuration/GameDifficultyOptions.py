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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm


@java_inherited_overloads
class GameDifficultyOptions(CommandForm):
    def _java_defaults(self):
        vars(self).setdefault("meUtil", None)
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        self.meUtil = MIDPUtil.getInstance()
        if "list_" not in vars(self): self.list_ = None
    

    @java_hints(commandListener="CommandListener", title="str", list_="BasicArrayList", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, commandListener, title, list_, backgrounBasicColor, foregroundBasicColor):
        GameDifficultyOptions._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.configuration.persistance.GameDifficultyFactory import GameDifficultyFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(GameDifficultyOptions, self).__init__(commandListener, title, backgrounBasicColor, foregroundBasicColor)
        GameDifficultyOptions._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.list_ = list_
        self.update()
        self.initCommands(commandListener)
        gameDifficultyFactory = GameDifficultyFactory.getInstance()
        self.setSelectedId(gameDifficultyFactory.getLevel())
    

    def open(self):
        java_super_call(super(GameDifficultyOptions, self), "open")
    

    # throws Exception
    def close(self):
        java_super_call(super(GameDifficultyOptions, self), "close")
        self.save()
    

    # throws Exception
    def save(self):
        from ab.org.allbinary.game.configuration.persistance.GameDifficultyFactory import GameDifficultyFactory
        gameDifficultyFactory = GameDifficultyFactory.getInstance()
        gameDifficultyFactory.setLevel(self.getSelectedId())
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        gameCommandsFactory = GameCommandsFactory.getInstance()
        self.removeAllCommands()
        self.addCommand(gameCommandsFactory.CLOSE_AND_SHOW_GAME_CANVAS)
        self.setCommandListener(cmdListener)
    

    # throws Exception
    def update(self):
        from ab.javax.microedition.lcdui.Choice import Choice
        self.deleteAll()
        self.add(self.list_, "Difficulty", Choice.EXCLUSIVE)
        java_super_call(super(GameDifficultyOptions, self), "update")
    

    @java_hints(list_="BasicArrayList", name="str", option="int")
    def add(self, list_, name, option):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        choiceGroup = self.getChoiceGroup(list_, name, option)
        if list_.size() > 0:
            choiceGroup.setSelectedIndex(0, True)
        self.meUtil.appendItem(self, choiceGroup)
    

    @java_hints(list_="BasicArrayList", name="str", option="int")
    def getChoiceGroup(self, list_, name, option):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        METHOD_NAME = "addChoiceGroup"
        NAME = "Adding Choice: "
        choiceGroup = ChoiceGroup(name, option, StringUtil.getInstance().getArrayInstance(), NullImage.NULL_IMAGE_ARRAY)
        size = list_.size()
        anyType = None
        for index in range(0, size):
            anyType = list_.objectArray[index]
            self.logUtil.putF(unicode(StringMaker().append(NAME).append(unicode(anyType))), self, METHOD_NAME)
            choiceGroup.append(unicode(anyType), NullImage.NULL_IMAGE)
        return choiceGroup
    

    @java_hints(id="int")
    def setSelectedId(self, id):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        choiceGroup = self.get(0)
        choiceGroup.setSelectedIndex(id, True)
    

    def getSelectedId(self):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        choiceGroup = self.get(0)
        return choiceGroup.getSelectedIndex()
    

    def getSelectedText(self):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        choiceGroup = self.get(0)
        value = int(int(choiceGroup.getString(choiceGroup.getSelectedIndex())))
        return value
# from javax.microedition.lcdui.Choice import Choice
# from javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.MIDPUtil import MIDPUtil
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.persistance.GameDifficultyFactory import GameDifficultyFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList


