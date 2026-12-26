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
# package org.allbinary.business.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CategoryUtil(object):
    CLASS_LOCK_OBJECT = None
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(categoryPath="AbPath")
    def getPathLevel(categoryPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.apache.commons.lang3.StringUtils import StringUtils
        with java_monitor(CategoryUtil.CLASS_LOCK_OBJECT):
            count = StringUtils.countMatches(unicode(categoryPath), AbPathData.getInstance().SEPARATOR)
            return count
    

    @staticmethod
    @java_hints(node="Node")
    def getNameFromNode(node):
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.business.category.CategoryData import CategoryData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Attr import Attr
        from ab.org.w3c.dom.NamedNodeMap import NamedNodeMap
        from ab.org.w3c.dom.Node import Node
        with java_monitor(CategoryUtil.CLASS_LOCK_OBJECT):
            attributes = node.getAttributes()
            attrNode = attributes.getNamedItem(CategoryData.getInstance().LABEL)
            if attrNode is not None:
                return attrNode.getValue()
            else:
                labelNode = DomSearchHelper.getNodeNoThrow(CategoryData.getInstance().LABEL, node.getChildNodes())
                if labelNode is not None:
                    return DomNodeHelper.getTextNodeValue(labelNode)
            return StringUtil.getInstance().EMPTY_STRING
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.thread.SynchObject import SynchObject
# from org.apache.commons.lang3.StringUtils import StringUtils
# from org.w3c.dom.Attr import Attr
# from org.w3c.dom.NamedNodeMap import NamedNodeMap
# from org.w3c.dom.Node import Node


def _CategoryUtil_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(CategoryUtil, "CLASS_LOCK_OBJECT", _CategoryUtil_CLASS_LOCK_OBJECT)

