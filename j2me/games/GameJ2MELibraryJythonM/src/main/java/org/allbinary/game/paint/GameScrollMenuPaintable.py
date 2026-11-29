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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.color.ColorChangeListener import ColorChangeListener
from ab.org.allbinary.game.paint.BasicGameDemoPaintable import BasicGameDemoPaintable


@java_inherited_overloads
class GameScrollMenuPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicGameDemoPaintable, ColorChangeListener))
    

    def __init__(self, mainDemoStatePaintable, ownershipPaintable, helpPaintableInterface, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.ColorChangeEventHandler import ColorChangeEventHandler
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        super(GameScrollMenuPaintable, self).__init__(mainDemoStatePaintable, ownershipPaintable, helpPaintableInterface)
        self.setColor(basicColor)
        ColorChangeEventHandler.getInstance().addListenerInterface(self)
    

    def setState(self, state):
        self.setCurrentStatePaintable(self.getMainDemoStatePaintable())
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        pass
    

    def setColor(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.FormPaintable import FormPaintable
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.graphics.form.item.ABStringComponent import ABStringComponent
        from ab.org.allbinary.graphics.form.item.ABTextItem import ABTextItem
        mainGameDemoStatePaintable = self.getMainDemoStatePaintable()
        formPaintable = mainGameDemoStatePaintable.getMenuPaintableInterface()
        scrollSelectionForm = formPaintable.getForm()
        mainGameDemoStatePaintable.getOwnershipPaintableInterface().setBasicColorP(basicColor)
        scrollSelectionForm.setButtonBasicColor(basicColor)
        item = None
        stringComponent = None
        for index in range(scrollSelectionForm.size() - 1, 0 - 1, -1):
            item = scrollSelectionForm.get(index)
            stringComponent = item.getLabelStringComponent()
            if stringComponent is not None:
                stringComponent.setForegroundBasicColor(basicColor)
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.ColorChangeEventHandler import ColorChangeEventHandler
# from org.allbinary.graphics.form.FormPaintable import FormPaintable
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.graphics.form.item.ABStringComponent import ABStringComponent
# from org.allbinary.graphics.form.item.ABTextItem import ABTextItem
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


