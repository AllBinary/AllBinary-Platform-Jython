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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.media.image.comparison.motion.MotionRectangles import MotionRectangles


@java_inherited_overloads
class ConsolidateMotionRectangles(MotionRectangles):
    NAME = "consolidatedMotionRectangles_"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self, motionRectangles):
        ConsolidateMotionRectangles._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(ConsolidateMotionRectangles, self).__init__(ConsolidateMotionRectangles.NAME, motionRectangles.getImageComparisonResult())
        ConsolidateMotionRectangles._init_fields(self)
        vector = motionRectangles.getVector()
        size = vector.size()
        for index in range(0, size):
            motionRectangle = vector.get(index)
            vector.add(motionRectangle.clone())
        self.consolidateMotionRectangles()
    

    def consolidateMotionRectangles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        vector = self.getVector()
        self.logUtil.putF("Start - Size Before: " + unicode(vector.size()), self, "consolidateMotionRectangleConstraints")
        removeVector = BasicArrayListD()
        size = vector.size()
        for index in range(0, size):
            motionRectangle = vector.get(index)
            for i in range(index + 1, vector.size()):
                motionRectangle2 = vector.get(i)
                rectangle = motionRectangle.getRectangle()
                rectangle2 = motionRectangle2.getRectangle()
                x2 = rectangle.x + rectangle.width
                y2 = rectangle.y + rectangle.height
                rightX = rectangle2.x + rectangle2.width
                bottomY = rectangle2.y + rectangle2.height
                if rectangle.x <= rectangle2.x and rectangle.y <= rectangle2.y and x2 >= rightX and y2 >= bottomY:
                    removeVector.add(motionRectangle2)
        self.remove(removeVector)
    

    def remove(self, removeVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        vector = self.getVector()
        size = removeVector.size()
        for index in range(0, size):
            vector.remove(removeVector.get(index))
# from java.awt.Rectangle import Rectangle
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


