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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.color.ColorChangeListener import ColorChangeListener
from ab.org.allbinary.game.paint.BasicGameDemoPaintable import BasicGameDemoPaintable


@java_inherited_overloads
class GameScrollMenuPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicGameDemoPaintable, ColorChangeListener))
    

    @java_hints(mainDemoStatePaintable="Paintable", ownershipPaintable="Paintable", helpPaintableInterface="Paintable", basicColor="BasicColor")
    def __init__(self, mainDemoStatePaintable, ownershipPaintable, helpPaintableInterface, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.ColorChangeEventHandler import ColorChangeEventHandler
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        super(GameScrollMenuPaintable, self).__init__(mainDemoStatePaintable, ownershipPaintable, helpPaintableInterface)
        self.setColor(basicColor)
        ColorChangeEventHandler.getInstance().addListenerInterface(self)
    

    @java_hints(state="int")
    def setState(self, state):
        self.setCurrentStatePaintable(self.getMainDemoStatePaintable())
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        pass
    

    @java_hints(basicColor="BasicColor")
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
        for index in range((_jw if [_jw for _jw in (scrollSelectionForm.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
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


