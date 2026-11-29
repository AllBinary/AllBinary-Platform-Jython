# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.BaseMenuBehavior import BaseMenuBehavior


@java_inherited_overloads
class InGameMenuBehavior(BaseMenuBehavior):
    instanceC = None

    def __init__(self):
        super(InGameMenuBehavior, self).__init__()
    

    @staticmethod
    def getInstance():
        return InGameMenuBehavior.instanceC
    

    # throws Exception
    def onDisplayChangeEvent(self, allBinaryGameCanvas, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        allBinaryGameCanvas.updateMenuFromEvent(displayChangeEvent)
    

    def initSpecialPaint(self, allBinaryGameCanvas):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasNonBotPaintable import GameCanvasNonBotPaintable
        allBinaryGameCanvas.setNonBotPaintableP(GameCanvasNonBotPaintable(allBinaryGameCanvas))
    

    # throws Exception
    def initMenu(self, allBinaryGameCanvas):
        allBinaryGameCanvas.initMenu2()
    

    # throws Exception
    def updateMenu(self, allBinaryGameCanvas):
        allBinaryGameCanvas.initMenu2()
    

    # throws Exception
    def popupMenu(self, allBinaryGameCanvas):
        allBinaryGameCanvas.popupMenu2()
    

    def closeMenu(self, allBinaryGameCanvas):
        allBinaryGameCanvas.closeMenu2()
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent


def _InGameMenuBehavior_instanceC():
    return InGameMenuBehavior()

lazy_static(InGameMenuBehavior, "instanceC", _InGameMenuBehavior_instanceC)

