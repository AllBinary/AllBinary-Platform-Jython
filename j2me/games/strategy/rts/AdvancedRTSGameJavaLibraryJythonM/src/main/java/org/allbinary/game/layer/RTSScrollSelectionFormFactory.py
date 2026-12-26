# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class RTSScrollSelectionFormFactory(object):
    

    # throws Exception
    @staticmethod
    @java_hints(formLabel="str", items="list[ABCustomItem]")
    def getInstance(formLabel, items):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.MultipleScrollSelectionHorizontalForm import MultipleScrollSelectionHorizontalForm
        from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        from ab.org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper
        basicColorFactory = BasicColorFactory.getInstance()
        touchButtonLocationHelper = TouchButtonLocationHelper()
        displayInfo = DisplayInfoSingleton.getInstance()
        menuX = CommonButtons.getInstance().STANDARD_BUTTON_SIZE + touchButtonLocationHelper.getColumnsRemainderHalf()
        width = displayInfo.getLastWidth() - ((_jw if [_jw for _jw in (menuX * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        menuRectangle = Rectangle(PointFactory.getInstance().createXY(menuX, 16), width, CommonButtons.getInstance().STANDARD_BUTTON_SIZE)
        return MultipleScrollSelectionHorizontalForm.createForm(formLabel, items, menuRectangle, FormTypeFactory.getInstance().HORIZONTAL_FORM, 0, basicColorFactory.BLACK, basicColorFactory.WHITE)
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
# from org.allbinary.graphics.form.MultipleScrollSelectionHorizontalForm import MultipleScrollSelectionHorizontalForm
# from org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm
# from org.allbinary.input.motion.button.CommonButtons import CommonButtons
# from org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper


