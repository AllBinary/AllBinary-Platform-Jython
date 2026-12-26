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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.image.comparison.motion.MotionRectangles import MotionRectangles


@java_inherited_overloads
class ConstrainedMotionRectangles(MotionRectangles):
    NAME = "constrainedMotionRectangles_"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("motionRectangleConstraintsInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "motionRectangleConstraintsInterface" not in vars(self): self.motionRectangleConstraintsInterface = None
    

    @java_hints(motionRectangleConstraintsInterface="MotionRectangleConstraintsInterface", motionRectangles="MotionRectangles")
    def __init__(self, motionRectangleConstraintsInterface, motionRectangles):
        ConstrainedMotionRectangles._java_defaults(self)
        super(ConstrainedMotionRectangles, self).__init__(ConstrainedMotionRectangles.NAME, motionRectangles.getImageComparisonResult())
        ConstrainedMotionRectangles._init_fields(self)
        self.setMotionRectangleConstraintsInterface(motionRectangleConstraintsInterface)
    

    # throws Exception
    @java_hints(motionRectangles="MotionRectangles")
    def applyMotionRectangleConstraints(self, motionRectangles):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil.putF("Start - Size Before: " + unicode(motionRectangles.getVector().size()), self, "applyMotionRectangleConstraints")
        bufferedImageArray = motionRectangles.getImageComparisonResult().getBufferedImages()
        bufferedImage = bufferedImageArray[1]
        vector = BasicArrayListD()
        vector2 = motionRectangles.getVector()
        size = vector2.size()
        for index in range(0, size):
            motionRectangle = vector2.get(index)
            rectangle = motionRectangle.getRectangle()
            isTooSmall = self.getMotionRectangleConstraintsInterface().isTooSmall(rectangle)
            if isTooSmall:
                continue
            isAreaTooSmall = self.getMotionRectangleConstraintsInterface().isAreaTooSmall(rectangle)
            if isAreaTooSmall:
                continue
            isTooBig = self.getMotionRectangleConstraintsInterface().isTooBig(rectangle)
            if isTooBig:
                continue
            isValid = self.getMotionRectangleConstraintsInterface().isValid(self.getImageComparisonResult().getFrameTwo(), bufferedImage, motionRectangle.getRectangle())
            if not (isValid):
                continue
            if not (isTooSmall) and not (isAreaTooSmall) and not (isTooBig) and isValid:
                vector.add(motionRectangle)
        self.setVector(vector)
    

    def getMotionRectangleConstraintsInterface(self):
        return self.motionRectangleConstraintsInterface
    

    @java_hints(motionRectangleConstraintsInterface="MotionRectangleConstraintsInterface")
    def setMotionRectangleConstraintsInterface(self, motionRectangleConstraintsInterface):
        self.motionRectangleConstraintsInterface = motionRectangleConstraintsInterface
# from java.awt.Rectangle import Rectangle
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


