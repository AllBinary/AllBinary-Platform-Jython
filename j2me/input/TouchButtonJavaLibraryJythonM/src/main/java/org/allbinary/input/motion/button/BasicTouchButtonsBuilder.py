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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.motion.button.BaseTouchInput import BaseTouchInput


@java_inherited_overloads
class BasicTouchButtonsBuilder(BaseTouchInput):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        BasicTouchButtonsBuilder._java_defaults(self)
        super(BasicTouchButtonsBuilder, self).__init__()
        BasicTouchButtonsBuilder._init_fields(self)
    

    def getList(self):
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        from ab.org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper
        from ab.org.allbinary.input.motion.button.BasicTouchButtonCellPositionFactory import BasicTouchButtonCellPositionFactory
        from ab.org.allbinary.input.motion.button.TouchButton import TouchButton
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.button.TouchButtonUpResource import TouchButtonUpResource
        from ab.org.allbinary.input.motion.button.TouchButton import TouchButton
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.button.TouchButtonDownResource import TouchButtonDownResource
        from ab.org.allbinary.input.motion.button.TouchButton import TouchButton
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.button.TouchButtonTurnLeftResource import TouchButtonTurnLeftResource
        from ab.org.allbinary.input.motion.button.TouchButton import TouchButton
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.button.TouchButtonTurnRightResource import TouchButtonTurnRightResource
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
            list_ = BasicArrayListD()
            commonButtons = CommonButtons.getInstance()
            touchButtonLocationHelper = TouchButtonLocationHelper()
            basicTouchButtonCellPositionFactory = BasicTouchButtonCellPositionFactory()
            UP = TouchButton.createButton(BasicTouchInputFactory.getInstance().UP, TouchButtonUpResource.getInstance(), commonButtons.NORMAL_BUTTON, basicTouchButtonCellPositionFactory.SECOND_FROM_BOTTOM_LEFT, touchButtonLocationHelper.getColumnsRemainderHalf(), touchButtonLocationHelper.getRowsRemainderHalf())
            DOWN = TouchButton.createButton(BasicTouchInputFactory.getInstance().DOWN, TouchButtonDownResource.getInstance(), commonButtons.NORMAL_BUTTON, basicTouchButtonCellPositionFactory.BOTTOM_LEFT, touchButtonLocationHelper.getColumnsRemainderHalf(), touchButtonLocationHelper.getRowsRemainderHalf())
            LEFT = TouchButton.createButton(BasicTouchInputFactory.getInstance().SPECIAL_BUTTON_FOUR, TouchButtonTurnLeftResource.getInstance(), commonButtons.NORMAL_BUTTON, basicTouchButtonCellPositionFactory.BOTTOM_SECOND_FROM_RIGHT, touchButtonLocationHelper.getColumnsRemainderHalf(), touchButtonLocationHelper.getRowsRemainderHalf())
            RIGHT = TouchButton.createButton(BasicTouchInputFactory.getInstance().SPECIAL_BUTTON_THREE, TouchButtonTurnRightResource.getInstance(), commonButtons.NORMAL_BUTTON, basicTouchButtonCellPositionFactory.BOTTOM_RIGHT, touchButtonLocationHelper.getColumnsRemainderHalf(), touchButtonLocationHelper.getRowsRemainderHalf())
            list_.add(UP)
            list_.add(LEFT)
            list_.add(RIGHT)
            list_.add(DOWN)
            return list_
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.GET_LIST, e)
            return BasicArrayListUtil.getInstance().getImmutableInstance()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


