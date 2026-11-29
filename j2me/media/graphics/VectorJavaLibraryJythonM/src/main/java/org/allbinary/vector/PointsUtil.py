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
# package org.allbinary.vector

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PointsUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PointsUtil.instance
    

    def adjustXY(self, points, x, y):
        size = len(points)
        newPoints = [[[0] * (0) for _ in range(0)] for _ in range(size)]
        for index in range(0, size):
            size2 = len(points[index])
            newPoints[index] = [[0] * (2) for _ in range(size2)]
            for index2 in range(0, size2):
                if points[index][index2][0] != 1000:
                    newPoints[index][index2][0] = points[index][index2][0] + x
                    newPoints[index][index2][1] = points[index][index2][1] + y
                else:
                    newPoints[index][index2][0] = 1000
                    newPoints[index][index2][1] = 1000
        return newPoints
    

    def adjust_j2(self, points, both):
        return self.adjust(points, both, both)
    

    def adjust_j3(self, points, x, y):
        newPoints = [[0] * (2) for _ in range(len(points))]
        for index2 in range(0, len(points)):
            if points[index2][0] != 1000:
                newPoints[index2][0] = points[index2][0] + x
                newPoints[index2][1] = points[index2][1] + y
            else:
                newPoints[index2][0] = 1000
                newPoints[index2][1] = 1000
        return newPoints

    def adjust(self, *args):
        implementation = PointsUtil.__dict__.get("adjust_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PointsUtil)(*args)
        return super(PointsUtil, self).adjust(*args)


def _PointsUtil_instance():
    return PointsUtil()

lazy_static(PointsUtil, "instance", _PointsUtil_instance)

