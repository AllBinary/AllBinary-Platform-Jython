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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventListener import DisplayChangeEventListener
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.game.displayable.canvas.MenuListener import MenuListener


@java_inherited_overloads
class GameCommandCanvas(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MyCanvas, MenuListener, DisplayChangeEventListener, UpdateMyFontInterface))
    id = 0
    def _java_defaults(self):
        vars(self).setdefault("repaintProcessor", None)
        vars(self).setdefault("gameInputStrings", None)
        vars(self).setdefault("foregroundBasicColor", None)
        vars(self).setdefault("backgroundBasicColor", None)
        vars(self).setdefault("inputToGameKeyMapping", None)
        vars(self).setdefault("gameKeyFactory", None)
        vars(self).setdefault("gameKeyEventFactory", None)
        vars(self).setdefault("downGameKeyEventHandler", None)
        vars(self).setdefault("upGameKeyEventHandler", None)
        vars(self).setdefault("repaintBehavior", None)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("foregroundColor", 0)
        vars(self).setdefault("backgroundColor", 0)
        vars(self).setdefault("menuInputProcessor", None)
        vars(self).setdefault("menuPaintable", None)
        vars(self).setdefault("menuForm", None)
        vars(self).setdefault("isSingleKeyRepeatableProcessing", False)
        vars(self).setdefault("fontHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.input.GameInputStrings import GameInputStrings
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
        from ab.org.allbinary.graphics.displayable.screen.ScreenRepaintProcessorFactory import ScreenRepaintProcessorFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.graphics.form.PaintableForm import PaintableForm
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        self.repaintProcessor = ScreenRepaintProcessorFactory.getInstance().create(self)
        self.gameInputStrings = GameInputStrings.getInstance()
        if "foregroundBasicColor" not in vars(self): self.foregroundBasicColor = None
        if "backgroundBasicColor" not in vars(self): self.backgroundBasicColor = None
        self.inputToGameKeyMapping = PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance().getInputMapping()
        self.gameKeyFactory = GameKeyFactory.getInstance()
        self.gameKeyEventFactory = GameKeyEventFactory.getInstance()
        self.downGameKeyEventHandler = DownGameKeyEventHandler.getInstance()
        self.upGameKeyEventHandler = UpGameKeyEventHandler.getInstance()
        if "repaintBehavior" not in vars(self): self.repaintBehavior = None
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        if "foregroundColor" not in vars(self): self.foregroundColor = 0
        if "backgroundColor" not in vars(self): self.backgroundColor = 0
        self.menuInputProcessor = NoMenuInputProcessor.getInstance()
        self.menuPaintable = NullPaintable.getInstance()
        self.menuForm = PaintableForm.getNullPaintableForm()
        self.isSingleKeyRepeatableProcessing = Features.getInstance().isFeature(InputFeatureFactory.getInstance().SINGLE_KEY_REPEAT_PRESS)
        self.fontHeight = 0
    

    @java_hints(cmdListener="CommandListener", name="str", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, cmdListener, name, backgroundBasicColor, foregroundBasicColor):
        GameCommandCanvas._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.game.displayable.RepaintBehavior import RepaintBehavior
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        super(GameCommandCanvas, self).__init__(name, CanvasStrings.getInstance().EMPTY_CHILD_NAME_LIST)
        GameCommandCanvas._init_fields(self)
        self.repaintBehavior = RepaintBehavior.getInstance()
        self.foregroundBasicColor = foregroundBasicColor
        self.backgroundBasicColor = backgroundBasicColor
        self.foregroundColor = int(self.foregroundBasicColor)
        self.backgroundColor = int(self.backgroundBasicColor)
        self.initCommands(cmdListener)
        if cmdListener is not NullCommandListener.NULL_COMMAND_LISTENER:
            try:
                self.initMenu()
                self.repaintProcessor.process()
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                raise RuntimeError()
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            font = graphics.getFont()
            self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).append(self.canvasStrings.FD_WIDTH).appendint(int(MyFontProcessor.defaultCharWidth(font))).append(self.canvasStrings.FD_HEIGHT).appendint(int(font.getHeight()))), self, self.canvasStrings.UPDATE_MEASUREMENT)
            self.fontHeight = font.getHeight()
            rectangle = self.createRectangle(self.menuForm.size())
            self.menuForm.init(rectangle, FormTypeFactory.getInstance().VERTICAL_CENTER_FORM)
            self.update()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT, e)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(displayChangeEvent="DisplayChangeEvent")
    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).append(unicode(DisplayInfoSingleton.getInstance()))), self, self.canvasStrings.ON_DISPLAY_CHANGE_EVENT)
        self.myFontProcessor = self.updateMyFontProcessor
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        self.removeAllCommands()
        self.addCommand(GameCommandsFactory.getInstance().CLOSE_AND_SHOW_GAME_CANVAS)
        self.setCommandListener(cmdListener)
    

    # throws Exception
    def initMenu(self):
        from ab.org.allbinary.game.displayable.canvas.ImmediateCommandFormInputProcessor import ImmediateCommandFormInputProcessor
        from ab.org.allbinary.graphics.form.FormPaintable import FormPaintable
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.ScrollSelectionFormNoneFactory import ScrollSelectionFormNoneFactory
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        form = self.createForm()
        self.menuForm = form
        if form is not ScrollSelectionFormNoneFactory.getInstance():
            self.setMenuInputProcessor(ImmediateCommandFormInputProcessor(BasicArrayListD(), -1, self, form))
            self.menuPaintable = FormPaintable(form)
        self.repaintBehavior.onChangeRepaint(self)
    

    # throws Exception
    def createForm(self):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.form.CommandCurrentSelectionFormFactory import CommandCurrentSelectionFormFactory
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.item.CommandTextItemArrayFactory import CommandTextItemArrayFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.graphics.form.item.validation.AllCommandsVisitor import AllCommandsVisitor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        items = CommandTextItemArrayFactory(AllCommandsVisitor()).getInstance(self.getCommandStack(), self.backgroundBasicColor, self.foregroundBasicColor)
        rectangle = self.createRectangle(len(items))
        return CommandCurrentSelectionFormFactory.getInstance(StringUtil.getInstance().EMPTY_STRING, items, rectangle, FormTypeFactory.getInstance().VERTICAL_CENTER_FORM, 15, False, self.backgroundBasicColor, self.foregroundBasicColor)
    

    @java_hints(size="int")
    def createRectangle(self, size):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        height = (_jw if [_jw for _jw in (size * self.fontHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        startY = (java_divide(self.displayInfo.getLastHeight() * 2, 3)) - height
        pointFactory = PointFactory.getInstance()
        rectangle = Rectangle(pointFactory.createXY(30, startY), self.displayInfo.getLastWidth() - 30, startY)
        return rectangle
    

    def open(self):
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        self.logUtil.putF(self.commonStrings.START, self, "open")
        BasicMotionGesturesHandler.getInstance().addListenerInterface(self.getMenuInputProcessor())
        GameKeyEventHandler.getInstance().addListener(self.getMenuInputProcessor())
        DisplayChangeEventHandler.getInstance().addListenerInterface(self)
    

    # throws Exception
    def close(self):
        from ab.org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CLOSE)
        BasicMotionGesturesHandler.getInstance().removeListener(self.getMenuInputProcessor())
        GameKeyEventHandler.getInstance().removeListener(self.getMenuInputProcessor())
        DisplayChangeEventHandler.getInstance().removeListener(self)
    

    # throws Exception
    def update(self):
        self.repaintProcessor.process()
    

    def getSourceId(self):
        return GameCommandCanvas.id
    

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
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.logUtil.putF(unicode(StringMaker().append(CommonSeps.getInstance().SPACE).appendint(keyCode)), self, self.gameInputStrings.KEY_PRESSED)
        self.addGameKeyEvent(keyCode, 0, False)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyReleasedByDevice(self, keyCode, deviceId):
        self.removeGameKeyEvent(keyCode, deviceId, False)
    

    @java_hints(keyCode="int", deviceId="int")
    def keyRepeatedByDevice(self, keyCode, deviceId):
        if self.isSingleKeyRepeatableProcessing:
            self.addGameKeyEvent(keyCode, deviceId, True)
    

    @java_hints(keyCode="int", deviceId="int", repeated="bool")
    def addGameKeyEvent(self, keyCode, deviceId, repeated):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(self, keyCode)
            if gameKey is not self.gameKeyFactory.NONE:
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self, gameKey)
                self.downGameKeyEventHandler.fireEvent(gameKeyEvent)
                self.downGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
            else:
                self.logUtil.putF(unicode(StringMaker().append(self.gameInputStrings.NO_KEY).appendint(keyCode)), self, self.gameInputStrings.ADD_KEY_EVENT)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.ADD_KEY_EVENT, e)
    

    @java_hints(keyCode="int", deviceId="int", repeated="bool")
    def removeGameKeyEvent(self, keyCode, deviceId, repeated):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        try:
            gameKey = self.inputToGameKeyMapping.getInstanceForCanvas(self, keyCode)
            if gameKey is not self.gameKeyFactory.NONE:
                gameKeyEvent = self.gameKeyEventFactory.getInstanceForInput(self, gameKey)
                self.upGameKeyEventHandler.fireEvent(gameKeyEvent)
                self.upGameKeyEventHandler.getInstanceForDevice(deviceId).fireEvent(gameKeyEvent)
            else:
                self.logUtil.putF(unicode(StringMaker().append(self.gameInputStrings.NO_KEY).appendint(keyCode)), self, self.gameInputStrings.REMOVE_KEY_EVENT)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put("Key Event Error", self, self.gameInputStrings.REMOVE_KEY_EVENT, e)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.menuPaintable.paint(graphics)
        self.repaintBehavior.repaint(self)
    

    @java_hints(menuInputProcessor="BasicMenuInputProcessor")
    def setMenuInputProcessor(self, menuInputProcessor):
        self.menuInputProcessor = menuInputProcessor
    

    def getMenuInputProcessor(self):
        return self.menuInputProcessor
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.NullCommandListener import NullCommandListener
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
# from org.allbinary.game.displayable.RepaintBehavior import RepaintBehavior
# from org.allbinary.game.input.GameInputStrings import GameInputStrings
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
# from org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
# from org.allbinary.graphics.displayable.screen.ScreenRepaintProcessorFactory import ScreenRepaintProcessorFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.graphics.form.CommandCurrentSelectionFormFactory import CommandCurrentSelectionFormFactory
# from org.allbinary.graphics.form.FormPaintable import FormPaintable
# from org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
# from org.allbinary.graphics.form.PaintableForm import PaintableForm
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.graphics.form.ScrollSelectionFormNoneFactory import ScrollSelectionFormNoneFactory
# from org.allbinary.graphics.form.item.CommandTextItemArrayFactory import CommandTextItemArrayFactory
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.graphics.form.item.validation.AllCommandsVisitor import AllCommandsVisitor
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.game.displayable.canvas.NoMenuInputProcessor import NoMenuInputProcessor


