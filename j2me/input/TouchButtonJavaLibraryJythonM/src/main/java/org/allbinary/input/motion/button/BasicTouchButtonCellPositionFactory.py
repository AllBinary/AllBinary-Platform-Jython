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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class BasicTouchButtonCellPositionFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "TOP_RIGHT" not in vars(self): self.TOP_RIGHT = None
        if "TOP_LEFT" not in vars(self): self.TOP_LEFT = None
        if "SECOND_FROM_TOP_LEFT" not in vars(self): self.SECOND_FROM_TOP_LEFT = None
        if "SECOND_FROM_TOP_RIGHT" not in vars(self): self.SECOND_FROM_TOP_RIGHT = None
        if "TOP_SECOND_FROM_LEFT" not in vars(self): self.TOP_SECOND_FROM_LEFT = None
        if "TOP_SECOND_FROM_RIGHT" not in vars(self): self.TOP_SECOND_FROM_RIGHT = None
        if "BOTTOM_RIGHT" not in vars(self): self.BOTTOM_RIGHT = None
        if "BOTTOM_SECOND_FROM_RIGHT" not in vars(self): self.BOTTOM_SECOND_FROM_RIGHT = None
        if "SECOND_FROM_BOTTOM_RIGHT" not in vars(self): self.SECOND_FROM_BOTTOM_RIGHT = None
        if "THIRD_FROM_BOTTOM_RIGHT" not in vars(self): self.THIRD_FROM_BOTTOM_RIGHT = None
        if "FOURTH_FROM_BOTTOM_RIGHT" not in vars(self): self.FOURTH_FROM_BOTTOM_RIGHT = None
        if "SECOND_FROM_BOTTOM_SECOND_FROM_RIGHT" not in vars(self): self.SECOND_FROM_BOTTOM_SECOND_FROM_RIGHT = None
        if "SECOND_FROM_BOTTOM_THIRD_FROM_RIGHT" not in vars(self): self.SECOND_FROM_BOTTOM_THIRD_FROM_RIGHT = None
        if "SECOND_FROM_BOTTOM_FOURTH_FROM_RIGHT" not in vars(self): self.SECOND_FROM_BOTTOM_FOURTH_FROM_RIGHT = None
        if "BOTTOM_THIRD_FROM_RIGHT" not in vars(self): self.BOTTOM_THIRD_FROM_RIGHT = None
        if "BOTTOM_FOURTH_FROM_RIGHT" not in vars(self): self.BOTTOM_FOURTH_FROM_RIGHT = None
        if "BOTTOM_SECOND_FROM_LEFT" not in vars(self): self.BOTTOM_SECOND_FROM_LEFT = None
        if "SECOND_FROM_BOTTOM_LEFT" not in vars(self): self.SECOND_FROM_BOTTOM_LEFT = None
        if "THIRD_FROM_BOTTOM_LEFT" not in vars(self): self.THIRD_FROM_BOTTOM_LEFT = None
        if "BOTTOM_LEFT" not in vars(self): self.BOTTOM_LEFT = None
        if "SECOND_FROM_BOTTOM_SECOND_FROM_LEFT" not in vars(self): self.SECOND_FROM_BOTTOM_SECOND_FROM_LEFT = None
    

    def __init__(self):
        from ab.org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper
        from ab.org.allbinary.graphics.CellPositionFactory import CellPositionFactory
        BasicTouchButtonCellPositionFactory._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        touchButtonLocationHelper = TouchButtonLocationHelper()
        cellPositionFactory = CellPositionFactory.getInstance()
        cellPositionFactory.init(touchButtonLocationHelper.getTotalColumns(), touchButtonLocationHelper.getTotalRows())
        self.TOP_LEFT = cellPositionFactory.getInstanceColRow(0, 0)
        self.TOP_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 1, 0)
        self.BOTTOM_LEFT = cellPositionFactory.getInstanceColRow(0, touchButtonLocationHelper.getTotalRows() - 1)
        self.BOTTOM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 1, touchButtonLocationHelper.getTotalRows() - 1)
        self.BOTTOM_SECOND_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 2, touchButtonLocationHelper.getTotalRows() - 1)
        self.SECOND_FROM_BOTTOM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 1, touchButtonLocationHelper.getTotalRows() - 2)
        self.SECOND_FROM_BOTTOM_SECOND_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 2, touchButtonLocationHelper.getTotalRows() - 2)
        self.BOTTOM_SECOND_FROM_LEFT = cellPositionFactory.getInstanceColRow(1, touchButtonLocationHelper.getTotalRows() - 1)
        self.SECOND_FROM_BOTTOM_LEFT = cellPositionFactory.getInstanceColRow(0, touchButtonLocationHelper.getTotalRows() - 2)
        self.SECOND_FROM_BOTTOM_SECOND_FROM_LEFT = cellPositionFactory.getInstanceColRow(1, touchButtonLocationHelper.getTotalRows() - 2)
        if touchButtonLocationHelper.getTotalRows() > 2:
            self.SECOND_FROM_TOP_LEFT = cellPositionFactory.getInstanceColRow(0, 1)
            self.SECOND_FROM_TOP_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 1, 1)
        else:
            self.SECOND_FROM_TOP_LEFT = cellPositionFactory.NONE
            self.SECOND_FROM_TOP_RIGHT = cellPositionFactory.NONE
        if touchButtonLocationHelper.getTotalRows() >= 4:
            self.THIRD_FROM_BOTTOM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 1, touchButtonLocationHelper.getTotalRows() - 3)
            self.FOURTH_FROM_BOTTOM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 1, touchButtonLocationHelper.getTotalRows() - 4)
            self.THIRD_FROM_BOTTOM_LEFT = cellPositionFactory.getInstanceColRow(0, touchButtonLocationHelper.getTotalRows() - 3)
        else:
            self.THIRD_FROM_BOTTOM_RIGHT = cellPositionFactory.NONE
            self.FOURTH_FROM_BOTTOM_RIGHT = cellPositionFactory.NONE
            self.THIRD_FROM_BOTTOM_LEFT = cellPositionFactory.NONE
        if touchButtonLocationHelper.getTotalColumns() >= 4:
            self.SECOND_FROM_BOTTOM_THIRD_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 3, touchButtonLocationHelper.getTotalRows() - 2)
            self.SECOND_FROM_BOTTOM_FOURTH_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 4, touchButtonLocationHelper.getTotalRows() - 2)
            self.BOTTOM_THIRD_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 3, touchButtonLocationHelper.getTotalRows() - 1)
            self.BOTTOM_FOURTH_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 4, touchButtonLocationHelper.getTotalRows() - 1)
            self.TOP_SECOND_FROM_LEFT = cellPositionFactory.getInstanceColRow(1, 0)
            self.TOP_SECOND_FROM_RIGHT = cellPositionFactory.getInstanceColRow(touchButtonLocationHelper.getTotalColumns() - 2, 0)
        else:
            self.SECOND_FROM_BOTTOM_THIRD_FROM_RIGHT = cellPositionFactory.NONE
            self.SECOND_FROM_BOTTOM_FOURTH_FROM_RIGHT = cellPositionFactory.NONE
            self.BOTTOM_THIRD_FROM_RIGHT = cellPositionFactory.NONE
            self.BOTTOM_FOURTH_FROM_RIGHT = cellPositionFactory.NONE
            self.TOP_SECOND_FROM_LEFT = cellPositionFactory.NONE
            self.TOP_SECOND_FROM_RIGHT = cellPositionFactory.NONE
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.graphics.CellPositionFactory import CellPositionFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


