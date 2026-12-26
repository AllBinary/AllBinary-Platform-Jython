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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.GameCommandCanvas import GameCommandCanvas


@java_inherited_overloads
class GameInputMappingInstructionsCanvas(GameCommandCanvas):
    DISPLAY = None
    CLOSE = None
    NAME = "GameInputMappingInstructionsCanvas"
    def _java_defaults(self):
        vars(self).setdefault("drawStringUtil", None)
        vars(self).setdefault("TITLE", None)
        vars(self).setdefault("instructions", None)
        vars(self).setdefault("colorFillPaintable", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.draw.DrawStringUtil import DrawStringUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.drawStringUtil = DrawStringUtil.getInstance()
        self.TITLE = "Input Instructions"
        self.instructions = ["Add Input Mapping:", "1. Select the desired action by generating a currently defined input for a given action.", "(Example: Press the '1' key to select the Fire action)", "2. Make the newly desired input for the selected action.", "(Example: Press 'f' to add it to the selected action)", "Note: If the input is already mapped to another action then it will not be added. You", "will need to deleted from the other action before adding it to another.", "Warning: Not all keys map for a given platform and show as Unknown.", StringUtil.getInstance().EMPTY_STRING, "Remove Input Mapping:", "1. Select the desired action by generating a currently defined input for a given action.", "(Example: Press the key '1' to select the Fire action)", "2. Select a mapped input for the selected action.", "(Example: Press the key '1' to select the '1' key input for the selected Fire action)", "3. Press the Delete Key."]
        if "colorFillPaintable" not in vars(self): self.colorFillPaintable = None
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(commandListener="CommandListener", allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def __init__(self, commandListener, allBinaryGameLayerManager):
        GameInputMappingInstructionsCanvas._java_defaults(self)
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
        super(GameInputMappingInstructionsCanvas, self).__init__(commandListener, GameInputMappingInstructionsCanvas.NAME, allBinaryGameLayerManager.getBackgroundBasicColor(), allBinaryGameLayerManager.getForegroundBasicColor())
        GameInputMappingInstructionsCanvas._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.colorFillPaintable = ColorFillPaintableFactory.getInstance().getInstance(allBinaryGameLayerManager.getBackgroundBasicColor(), False)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        self.removeAllCommands()
        self.addCommand(GameInputMappingInstructionsCanvas.CLOSE)
        self.setCommandListener(cmdListener)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.colorFillPaintable.paint(graphics)
        halfWidth = self.displayInfo.getLastHalfWidth()
        beginWidth = (graphics.getFont().stringWidth(self.TITLE) >> 1)
        graphics.setColor(self.foregroundColor)
        graphics.drawString(self.TITLE, (_jw if [_jw for _jw in (halfWidth - beginWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.fontHeight, self.anchor)
        self.drawStringUtil.drawCenterStrings(graphics, self.instructions, self.displayInfo.getLastWidth(), self.fontHeight, halfWidth, (_jw if [_jw for _jw in (3 * self.fontHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        java_super_call(super(GameInputMappingInstructionsCanvas, self), "paint", graphics)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.paint.ColorFillBasePaintable import ColorFillBasePaintable
# from org.allbinary.game.paint.ColorFillPaintableFactory import ColorFillPaintableFactory
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.draw.DrawStringUtil import DrawStringUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


def _GameInputMappingInstructionsCanvas_DISPLAY():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Help", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

lazy_static(GameInputMappingInstructionsCanvas, "DISPLAY", _GameInputMappingInstructionsCanvas_DISPLAY)

def _GameInputMappingInstructionsCanvas_CLOSE():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Close", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

lazy_static(GameInputMappingInstructionsCanvas, "CLOSE", _GameInputMappingInstructionsCanvas_CLOSE)

