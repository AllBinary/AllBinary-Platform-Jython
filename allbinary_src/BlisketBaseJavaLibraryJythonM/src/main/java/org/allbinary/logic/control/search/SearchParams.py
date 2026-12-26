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
# package org.allbinary.logic.control.search

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class SearchParams(object):

    def _init_fields(self):
        if "columnsAndSearchValues" not in vars(self): self.columnsAndSearchValues = None
        if "order" not in vars(self): self.order = None
        if "sortBy" not in vars(self): self.sortBy = None
        if "listLength" not in vars(self): self.listLength = None
        if "startPage" not in vars(self): self.startPage = None
        if "endPage" not in vars(self): self.endPage = None
    

    @java_hints(request="HttpServletRequest")
    def __init__(self, request):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        SearchParams._init_fields(self)
        self.columnsAndSearchValues = StdUtil.getInstance().createHashMap()
        self.setLength(request.getParameter(SearchData.LENGTH))
        self.setOrder(request.getParameter(SearchData.ORDER))
        page = request.getParameter(SearchData.PAGE)
        self.setStartPage(page)
        self.setEndPage(page)
        self.setSortBy(request.getParameter(SearchData.SORTBY))
        index = 0
        columnName = request.getParameter((SearchData.COLUMNNAME if SearchData.COLUMNNAME is not None else "null") + "[0]")
        columnValue = request.getParameter((SearchData.COLUMNVALUE if SearchData.COLUMNVALUE is not None else "null") + "[0]")
        while columnName is not None:
            self.add(columnName, columnValue)
            index = index + 1 if index != 2147483647 else -2147483648
            columnName = request.getParameter((SearchData.COLUMNNAME if SearchData.COLUMNNAME is not None else "null") + "[" + unicode(index) + "]")
            columnValue = request.getParameter((SearchData.COLUMNVALUE if SearchData.COLUMNVALUE is not None else "null") + "[" + unicode(index) + "]")
    

    @java_hints(column="str", value="str")
    def add(self, column, value):
        self.columnsAndSearchValues.put(column, value)
    

    @java_hints(value="str")
    def setOrder(self, value):
        self.order = value
    

    @java_hints(value="str")
    def setSortBy(self, value):
        self.sortBy = value
    

    @java_hints(value="str")
    def setLength(self, value):
        self.listLength = value
    

    @java_hints(value="str")
    def setStartPage(self, value):
        self.startPage = value
    

    @java_hints(value="str")
    def setEndPage(self, value):
        self.endPage = value
    

    def get(self):
        from ab.java.util.HashMap import HashMap
        return self.columnsAndSearchValues
    

    def getOrder(self):
        return self.order
    

    def getSortBy(self):
        return self.sortBy
    

    def getLength(self):
        return self.listLength
    

    def getLengthInt(self):
        if self.listLength is not None:
            return int(self.listLength)
        else:
            return int(0)
    

    def getStartPage(self):
        return self.startPage
    

    def getEndPage(self):
        return self.endPage
    

    def getStartPageInt(self):
        if self.startPage is not None:
            return int(self.startPage)
        else:
            return int(0)
    

    def getEndPageInt(self):
        if self.endPage is not None:
            return int(self.endPage)
        else:
            return int(0)
    

    # throws Exception
    @java_hints(document="Document")
    def getParamsNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        paramsNode = getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, SearchData.PARAMS, SearchData.PARAMS)
        paramsNode.appendChild(self.getFieldsNode(document))
        paramsNode.appendChild(self.getOrderNode(document))
        paramsNode.appendChild(self.getSortByNode(document))
        paramsNode.appendChild(self.getLengthNode(document))
        return paramsNode
    

    # throws Exception
    @java_hints(document="Document")
    def getFieldsNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.data.tree.dom.ToDomHelper import ToDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        fieldsNode = getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, SearchData.FIELDS, unicode(int(self.columnsAndSearchValues.size())))
        set = self.columnsAndSearchValues.keySet()
        searchValueArray = set.toArray()
        size = len(searchValueArray)
        for index in range(0, size):
            key = searchValueArray[index]
            searchValue = self.columnsAndSearchValues.get(key)
            fieldsNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j4_1", ModDomHelper.createNameValueNodes)(document, SearchData.FIELD, key, ToDomHelper.convertNull(searchValue)))
        return fieldsNode
    

    # throws Exception
    @java_hints(document="Document")
    def getOrderNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.data.tree.dom.ToDomHelper import ToDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, SearchData.ORDER, ToDomHelper.convertNull(self.getOrder()))
    

    # throws Exception
    @java_hints(document="Document")
    def getSortByNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.data.tree.dom.ToDomHelper import ToDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, SearchData.SORTBY, ToDomHelper.convertNull(self.getSortBy()))
    

    # throws Exception
    @java_hints(document="Document")
    def getLengthNode(self, document):
        from ab.org.allbinary.logic.control.search.SearchData import SearchData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.data.tree.dom.ToDomHelper import ToDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, SearchData.LENGTH, ToDomHelper.convertNull(self.getLength()))
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.data.tree.dom.ToDomHelper import ToDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


