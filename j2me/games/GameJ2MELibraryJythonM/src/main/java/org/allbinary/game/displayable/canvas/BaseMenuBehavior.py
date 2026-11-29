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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BaseMenuBehavior(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return BaseMenuBehavior.instance
    

    # throws Exception
    def onDisplayChangeEvent(self, allBinaryGameCanvas, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        pass
    

    def initSpecialPaint(self, allBinaryGameCanvas):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        allBinaryGameCanvas.setNonBotPaintableP(NullPaintable.getInstance())
    

    # throws Exception
    def initMenu(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def updateMenu(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def popupMenu(self, allBinaryGameCanvas):
        pass
    

    def closeMenu(self, allBinaryGameCanvas):
        pass
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable


def _BaseMenuBehavior_instance():
    return BaseMenuBehavior()

lazy_static(BaseMenuBehavior, "instance", _BaseMenuBehavior_instance)

