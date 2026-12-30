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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.mapping.InputMappingInterface import InputMappingInterface
from ab.org.allbinary.game.displayable.canvas.GameCommandCanvas import GameCommandCanvas


@java_inherited_overloads
class GameInputMappingCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameCommandCanvas, InputMappingInterface))
    NAME = "GameInputMappingCanvas"
    DISPLAY = None
    DEFAULT = None
    def _java_defaults(self):
        vars(self).setdefault("paintable", None)
        vars(self).setdefault("helpPaintable", None)
        vars(self).setdefault("colorFillPaintable", None)
        vars(self).setdefault("inputMapping", None)
        vars(self).setdefault("NONE", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("selectedGameKey", None)
        vars(self).setdefault("selectedInput", None)
        vars(self).setdefault("inputFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        if "paintable" not in vars(self): self.paintable = None
        if "helpPaintable" not in vars(self): self.helpPaintable = None
        if "colorFillPaintable" not in vars(self): self.colorFillPaintable = None
        if "inputMapping" not in vars(self): self.inputMapping = None
        self.NONE = GameKeyFactory.getInstance().NONE
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        self.selectedGameKey = self.NONE
        self.selectedInput = self.NONE
        self.inputFactory = InputFactory.getInstance()
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", commandListener="CommandListener", allBinaryGameLayerManager="AllBinaryGameLayerManager", helpPaintable="HelpPaintable")
    def __init__(self, abeClientInformation, commandListener, allBinaryGameLayerManager, helpPaintable):
        GameInputMappingCanvas._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
        from ab.org.allbinary.game.paint.help.HelpPaintable import HelpPaintable
        from ab.org.allbinary.game.paint.help.InputMappingHelpPaintable import InputMappingHelpPaintable
        from ab.org.allbinary.graphics.paint.ProcessPaintable import ProcessPaintable
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(GameInputMappingCanvas, self).__init__(commandListener, GameInputMappingCanvas.NAME, allBinaryGameLayerManager.getBackgroundBasicColor(), allBinaryGameLayerManager.getForegroundBasicColor())
        GameInputMappingCanvas._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        if helpPaintable is None:
            raise Exception("Help Paintable Exception")
        self.abeClientInformation = abeClientInformation
        self.helpPaintable = helpPaintable
        self.inputMapping = PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance()
        self.paintable = ProcessPaintable()
        self.colorFillPaintable = ColorFillPaintableFactory.getInstance().getInstance(allBinaryGameLayerManager.getBackgroundBasicColor(), False)
    

    # throws Exception
    def close(self):
        java_super_call(super(GameInputMappingCanvas, self), "close")
        self.paintable.process()
        self.selectedGameKey = self.NONE
        self.selectedInput = self.NONE
        self.update()
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.org.allbinary.game.displayable.canvas.GameInputMappingInstructionsCanvas import GameInputMappingInstructionsCanvas
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        self.removeAllCommands()
        self.addCommand(GameCommandsFactory.getInstance().CLOSE_AND_SHOW_GAME_CANVAS)
        self.addCommand(GameInputMappingCanvas.DEFAULT)
        self.addCommand(GameInputMappingInstructionsCanvas.DISPLAY)
        self.setCommandListener(cmdListener)
    

    @java_hints(keyCode="int")
    def keyPressed(self, keyCode):
        self.keyPressedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int")
    def keyReleased(self, keyCode):
        self.keyReleasedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int")
    def keyRepeated(self, keyCode):
        self.keyRepeatedByDevice(keyCode, 0)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyPressedByDevice(self, keyCode, deviceId):
        self.addGameKey(keyCode, False)
        java_super_call(super(GameInputMappingCanvas, self), "keyPressedByDevice", keyCode, 0)
    

    @java_hints(keyCode="int", repeated="bool")
    def addGameKey(self, keyCode, repeated):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            self.logUtil.putF(unicode(StringMaker().append("Raw Device Key Code: ").append(format((keyCode) & 0xFFFFFFFF, "x"))), self, self.gameInputStrings.ADD_KEY_EVENT)
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(self, keyCode)
            input = self.inputFactory.getInstanceById(keyCode)
            self.processInputMapping(gameKey, input)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.ADD_KEY_EVENT, e)
    

    # throws Exception
    @java_hints(gameKey="GameKey", input="Input")
    def processInputMapping(self, gameKey, input):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("Start Passed GameKey: ")
        stringBuffer.append(self.stringUtil.toString(gameKey))
        stringBuffer.append(" Input: ")
        stringBuffer.append(self.stringUtil.toString(input))
        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.PROCESS)
        if self.selectedGameKey is not self.NONE:
            self.gameActionCrud(gameKey, input)
        else:
            self.setSelectedAction(gameKey)
    

    @java_hints(gameKey="GameKey")
    def setSelectedAction(self, gameKey):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append("Selected GameKey: ").append(self.stringUtil.toString(gameKey))), self, "setSelectedAction")
        self.selectedGameKey = gameKey
        self.selectedInput = self.NONE
        self.helpPaintable.update(self.selectedGameKey, self.selectedInput)
        self.repaintBehavior.onChangeRepaint(self)
    

    # throws Exception
    @java_hints(gameKey="GameKey", input="Input")
    def gameActionCrud(self, gameKey, input):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringBuffer.append("Start GameKey: ")
        stringBuffer.append(self.stringUtil.toString(self.selectedGameKey))
        stringBuffer.append(" Input: ")
        stringBuffer.append(self.stringUtil.toString(self.selectedInput))
        self.logUtil.putF(unicode(stringBuffer), self, "gameActionCrud")
        if self.selectedInput is self.NONE:
            list_ = self.inputMapping.getInputMapping().getMappedInput(self.selectedGameKey)
            isInputAlreadyMappedToSelectedAction = list_.contains(input)
            if isInputAlreadyMappedToSelectedAction:
                self.logUtil.putF(unicode(StringMaker().append("Already Mapped Input: ").append(self.stringUtil.toString(input))), self, "gameActionCrud")
                self.selectedInput = input
                self.helpPaintable.update(self.selectedGameKey, self.selectedInput)
                self.repaintBehavior.onChangeRepaint(self)
            else:
                self.addNewMapping(gameKey, input)
        elif self.inputMapping.isDelete(input):
            self.deleteCurrentMapping()
        else:
            self.setSelectedAction(gameKey)
    

    # throws Exception
    @java_hints(gameKey="GameKey", input="Input")
    def addNewMapping(self, gameKey, input):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        METHOD_NAME = "addNewMapping"
        self.logUtil.putF(self.commonStrings.START, self, METHOD_NAME)
        isInputAlreadyMapped = self.inputMapping.getInputMapping().isMapped(input)
        if not (isInputAlreadyMapped) and not (self.inputMapping.isSystemInput(input)):
            stringBuffer = StringMaker()
            stringBuffer.append("Add Key Mapping : GameKey: ")
            stringBuffer.append(self.stringUtil.toString(self.selectedGameKey))
            stringBuffer.append(" Input: ")
            stringBuffer.append(self.stringUtil.toString(self.selectedInput))
            self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
            self.inputMapping.getInputMapping().add(self.selectedGameKey, input)
            self.selectedInput = input
            self.update()
        else:
            self.logUtil.putF("Unable to add Mapping since one already exists or is MENU, HOME, or BACK key and setting selected action to what it is already mapped to", self, METHOD_NAME)
            self.setSelectedAction(gameKey)
    

    # throws Exception
    def deleteCurrentMapping(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        METHOD_NAME = "deleteCurrentMapping"
        list_ = self.inputMapping.getInputMapping().getMappedInput(self.selectedGameKey)
        if list_.size() > 1:
            stringBuffer = StringMaker()
            stringBuffer.append("Start GameKey: ")
            stringBuffer.append("Remove Key Mapping: GameKey: ")
            stringBuffer.append(self.stringUtil.toString(self.selectedGameKey))
            stringBuffer.append(" Input: ")
            stringBuffer.append(self.stringUtil.toString(self.selectedInput))
            self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
            self.inputMapping.getInputMapping().remove(self.selectedGameKey, self.selectedInput)
            self.selectedInput = self.NONE
            self.update()
        else:
            self.logUtil.putF("Can't Remove Last Key Mapping", self, METHOD_NAME)
    

    # throws Exception
    def setDefault(self):
        self.inputMapping.setDefault(self.abeClientInformation)
        self.helpPaintable.update(self.NONE, self.NONE)
        self.repaintBehavior.onChangeRepaint(self)
    

    # throws Exception
    def update(self):
        self.inputMapping.update(self.abeClientInformation)
        self.helpPaintable.update(self.selectedGameKey, self.selectedInput)
        self.repaintBehavior.onChangeRepaint(self)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.colorFillPaintable.paint(graphics)
        self.helpPaintable.paint(graphics)
        self.paintable.paint(graphics)
        java_super_call(super(GameInputMappingCanvas, self), "paint", graphics)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.mapping.PersistentInputMapping import PersistentInputMapping
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.paint.ColorFillBasePaintable import ColorFillBasePaintable
# from org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
# from org.allbinary.game.paint.help.HelpPaintable import HelpPaintable
# from org.allbinary.game.paint.help.InputMappingHelpPaintable import InputMappingHelpPaintable
# from org.allbinary.graphics.paint.ProcessPaintable import ProcessPaintable
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _GameInputMappingCanvas_DISPLAY():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Controls", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 2)

lazy_static(GameInputMappingCanvas, "DISPLAY", _GameInputMappingCanvas_DISPLAY)

def _GameInputMappingCanvas_DEFAULT():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Default", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 2)

lazy_static(GameInputMappingCanvas, "DEFAULT", _GameInputMappingCanvas_DEFAULT)

