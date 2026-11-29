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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class VectorExplosionGenerator(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.pipeline.RandomRotationFactory import RandomRotationFactory
        self.RANDOM = VectorExplosionType()
        self.ROTATION = VectorExplosionType()
        self.vectorAnimationUtil = VectorAnimationUtil.getInstance()
        self.randomRotationFactory = RandomRotationFactory.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return VectorExplosionGenerator.instance
    

    def __init__(self):
        VectorExplosionGenerator._init_fields(self)
    

    # throws Exception
    def createList(self, list_, howMuch, type_):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        point = None
        size = list_.size()
        points = [[0] * (2) for _ in range(size)]
        for index in range(0, size):
            point = list_.objectArray[index]
            points[index][0] = point.getX()
            points[index][1] = point.getY()
        return self.createListFromPoints(list_, points, howMuch, type_)
    

    # throws Exception
    def getInstance_j3(self, points, howMuch, type_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pointsBasicArrayList = self.getInstanceStartFrame(points, howMuch, type_, True)
        tempBasicArrayList = pointsBasicArrayList.objectArray[0]
        newPoints = self.vectorAnimationUtil.toAnimationArrayFromListOfPointListWithPointsPerFrame(pointsBasicArrayList, tempBasicArrayList.size())
        return newPoints

    def getInstance(self=None, *args):
        if self is None and not args: return VectorExplosionGenerator.getInstance_j0()
        implementation = VectorExplosionGenerator.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, VectorExplosionGenerator)(*args)
        return super(VectorExplosionGenerator, self).getInstance(*args)
    

    # throws Exception
    def getInstanceStartFrame(self, points, howMuch, type_, startFrame):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        try:
            pointsBasicArrayList = BasicArrayListS(howMuch)
            pointsBasicArrayList.add(self.createPointsBasicArrayList(points))
            frameIndex = 0
            tempBasicArrayList = None
            pointBasicArrayList = None
            while frameIndex < howMuch:
                tempBasicArrayList = pointsBasicArrayList.objectArray[frameIndex]
                pointBasicArrayList = self.createListFromPoints(tempBasicArrayList, points, howMuch, type_)
                pointsBasicArrayList.add(pointBasicArrayList)
                frameIndex += 1
            if not (startFrame):
                pointsBasicArrayList.removeAt(0)
            return pointsBasicArrayList
        except Exception as e:
            raise e
    

    # throws Exception
    def createListFromPoints(self, tempBasicArrayList, points, howMuch, type_):
        from ab.org.allbinary.graphics.pipeline.RandomTranslation import RandomTranslation
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        index = 0
        pointBasicArrayList = BasicArrayListD()
        sectionBasicArrayList = None
        while index < len(points):
            sectionBasicArrayList = BasicArrayListD()
            while points[index][0] != 1000:
                sectionBasicArrayList.add(tempBasicArrayList.objectArray[index])
                index += 1
                if index >= len(points):
                    break
            sectionBasicArrayList = RandomTranslation.getInstance(sectionBasicArrayList, howMuch)
            if type_ == self.ROTATION:
                sectionBasicArrayList = self.randomRotationFactory.getInstanceList(sectionBasicArrayList, howMuch)
            size = sectionBasicArrayList.size()
            for index2 in range(0, size):
                pointBasicArrayList.add(sectionBasicArrayList.objectArray[index2])
            if index >= len(points):
                break
            elif points[index][0] == 1000:
                pointBasicArrayList.add(tempBasicArrayList.objectArray[index])
                index += 1
        return pointBasicArrayList
    

    # throws Exception
    def createPointsBasicArrayList(self, points):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        if len(points) == 0:
            raise Exception("Not Points Provided")
        firstPointBasicArrayList = BasicArrayListS(len(points))
        pointFactory = PointFactory.getInstance()
        for index in range(0, len(points)):
            firstPointBasicArrayList.add(pointFactory.createXY(points[index][0], points[index][1]))
        return firstPointBasicArrayList
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.pipeline.RandomRotationFactory import RandomRotationFactory
# from org.allbinary.graphics.pipeline.RandomTranslation import RandomTranslation
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListS import BasicArrayListS
from ab.org.allbinary.animation.VectorExplosionType import VectorExplosionType
from ab.org.allbinary.animation.VectorAnimationUtil import VectorAnimationUtil


def _VectorExplosionGenerator_instance():
    return VectorExplosionGenerator()

lazy_static(VectorExplosionGenerator, "instance", _VectorExplosionGenerator_instance)

