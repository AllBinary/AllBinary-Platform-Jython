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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.image.ImageProcessorInputCompositeInterface import ImageProcessorInputCompositeInterface
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class ImageUnifierJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, ImageProcessorInputCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageStrings", None)
        vars(self).setdefault("imagesRatioUtil", None)
        vars(self).setdefault("imageProcessorInput", None)
        vars(self).setdefault("icon", None)
        vars(self).setdefault("imageUnifierProperties", None)
        vars(self).setdefault("result", None)
        vars(self).setdefault("isImageFillIn", False)
        vars(self).setdefault("avgRatioJTextField", None)
        vars(self).setdefault("cellHeightJTextField", None)
        vars(self).setdefault("cellRatioJTextField", None)
        vars(self).setdefault("cellWidthJTextField", None)
        vars(self).setdefault("columnsJTextField", None)
        vars(self).setdefault("downJButton", None)
        vars(self).setdefault("fudgeItJButton", None)
        vars(self).setdefault("imageJList", None)
        vars(self).setdefault("jButton1", None)
        vars(self).setdefault("jButton2", None)
        vars(self).setdefault("jButtonOrder", None)
        vars(self).setdefault("jLabel1", None)
        vars(self).setdefault("jLabel2", None)
        vars(self).setdefault("jLabel3", None)
        vars(self).setdefault("jLabel4", None)
        vars(self).setdefault("jLabel5", None)
        vars(self).setdefault("jLabel6", None)
        vars(self).setdefault("jPanel1", None)
        vars(self).setdefault("jScrollPane1", None)
        vars(self).setdefault("jScrollPane2", None)
        vars(self).setdefault("rowsJTextField", None)
        vars(self).setdefault("upJButton", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.ImageStrings import ImageStrings
        from ab.org.allbinary.media.image.ImagesRatioUtil import ImagesRatioUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageStrings = ImageStrings.getInstance()
        self.imagesRatioUtil = ImagesRatioUtil.getInstance()
        if "imageProcessorInput" not in vars(self): self.imageProcessorInput = None
        if "icon" not in vars(self): self.icon = None
        if "imageUnifierProperties" not in vars(self): self.imageUnifierProperties = None
        if "result" not in vars(self): self.result = None
        self.isImageFillIn = True
        if "avgRatioJTextField" not in vars(self): self.avgRatioJTextField = None
        if "cellHeightJTextField" not in vars(self): self.cellHeightJTextField = None
        if "cellRatioJTextField" not in vars(self): self.cellRatioJTextField = None
        if "cellWidthJTextField" not in vars(self): self.cellWidthJTextField = None
        if "columnsJTextField" not in vars(self): self.columnsJTextField = None
        if "downJButton" not in vars(self): self.downJButton = None
        if "fudgeItJButton" not in vars(self): self.fudgeItJButton = None
        if "imageJList" not in vars(self): self.imageJList = None
        if "jButton1" not in vars(self): self.jButton1 = None
        if "jButton2" not in vars(self): self.jButton2 = None
        if "jButtonOrder" not in vars(self): self.jButtonOrder = None
        if "jLabel1" not in vars(self): self.jLabel1 = None
        if "jLabel2" not in vars(self): self.jLabel2 = None
        if "jLabel3" not in vars(self): self.jLabel3 = None
        if "jLabel4" not in vars(self): self.jLabel4 = None
        if "jLabel5" not in vars(self): self.jLabel5 = None
        if "jLabel6" not in vars(self): self.jLabel6 = None
        if "jPanel1" not in vars(self): self.jPanel1 = None
        if "jScrollPane1" not in vars(self): self.jScrollPane1 = None
        if "jScrollPane2" not in vars(self): self.jScrollPane2 = None
        if "rowsJTextField" not in vars(self): self.rowsJTextField = None
        if "upJButton" not in vars(self): self.upJButton = None
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def __init__(self, imageProcessorInput):
        ImageUnifierJPanel._java_defaults(self)
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        super(ImageUnifierJPanel, self).__init__()
        ImageUnifierJPanel._init_fields(self)
        self.initComponents()
        self.setImageProcessorInput(imageProcessorInput)
    

    def init(self):
        from ab.org.allbinary.image.gui.ImageIconUnique import ImageIconUnique
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        try:
            imageProcessorInput = self.getImageProcessorInput()
            bufferedImageArray = imageProcessorInput.getBufferedImageArray()
            self.icon = [None] * (len(bufferedImageArray))
            defaultListModel = DefaultListModel()
            for index in range(0, len(bufferedImageArray)):
                width = bufferedImageArray[index].getWidth()
                height = bufferedImageArray[index].getHeight()
                newWidth = 52
                oldRatio = (width / height if height else java_fdiv(width, height))
                newHeight = java_d2i(((float(newWidth) / oldRatio if oldRatio else java_fdiv(float(newWidth), oldRatio))))
                iconBufferedImage = ImageUtil.getInstance().createBufferedImage(bufferedImageArray[index], newWidth, newHeight, True)
                self.icon.__setitem__(index, ImageIconUnique(iconBufferedImage, index))
                defaultListModel.addElement(self.icon[index])
            self.imageJList.setModel(defaultListModel)
            self.updateOnPropertiesChange()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
    

    def updateImage_j0(self):
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        try:
            bufferedImageArray = self.getImageProcessorInput().getBufferedImageArray()
            tempBufferedImageArray = [None] * (len(bufferedImageArray))
            for index in range(0, len(bufferedImageArray)):
                indexedImageIcon = self.imageJList.getModel().getElementAt(index)
                bufferedImage = ImageUtil.getInstance().createBufferedImage(bufferedImageArray[indexedImageIcon.getId()], self.imageUnifierProperties.getImageUnifierCell().getWidth(), self.imageUnifierProperties.getImageUnifierCell().getHeight(), False)
                tempBufferedImageArray[index] = bufferedImage
            totalImages = (_jw if [_jw for _jw in (self.imageUnifierProperties.getRows() * self.imageUnifierProperties.getColumns(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            averageRatio = self.imagesRatioUtil.getAverage(tempBufferedImageArray, totalImages)
            averageRatioString = unicode(float(averageRatio))
            if len(averageRatioString) > 4:
                averageRatioString = java_substring(averageRatioString, 0, 4)
            self.avgRatioJTextField.setText(averageRatioString)
            self.fudgeItJButton.setEnabled(False)
            if not (self.imagesRatioUtil.isEqual(tempBufferedImageArray, totalImages)):
                if self.isImageFillIn:
                    self.fudgeItJButton.setEnabled(True)
            self.updateImage(tempBufferedImageArray)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "updateImage", e)
    

    def updateImageWithFudgedImages(self):
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        try:
            bufferedImageArray = self.getImageProcessorInput().getBufferedImageArray()
            tempBufferedImageArray = [None] * (len(bufferedImageArray))
            for index in range(0, len(bufferedImageArray)):
                indexedImageIcon = self.imageJList.getModel().getElementAt(index)
                bufferedImage = ImageUtil.getInstance().createBufferedImage(bufferedImageArray[indexedImageIcon.getId()], self.imageUnifierProperties.getImageUnifierCell().getWidth(), self.imageUnifierProperties.getImageUnifierCell().getHeight(), False)
                tempBufferedImageArray[index] = bufferedImage
            totalImages = (_jw if [_jw for _jw in (self.imageUnifierProperties.getRows() * self.imageUnifierProperties.getColumns(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            averageRatio = self.imagesRatioUtil.getAverage(tempBufferedImageArray, totalImages)
            fudgedBufferedImageArray = self.imagesRatioUtil.fudge(tempBufferedImageArray, totalImages, averageRatio)
            self.updateImage(fudgedBufferedImageArray)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "updateImageWithFudgedImages", e)
    

    @java_hints(tempBufferedImageArray="list[BufferedImage]")
    def updateImage_j1(self, tempBufferedImageArray):
        from ab.org.allbinary.media.image.ImageUnifierUtil import ImageUnifierUtil
        self.result = ImageUnifierUtil.getInstance().getImage(tempBufferedImageArray, self.imageUnifierProperties)
        image = ImageIcon(self.result)
        label = JLabel(image)
        self.jScrollPane2.getViewport().add(label)
        self.updateUI()

    def updateImage(self, *args):
        implementation = ImageUnifierJPanel.__dict__.get("updateImage_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageUnifierJPanel)(*args)
        return super(ImageUnifierJPanel, self).updateImage(*args)
    

    def updateOnPropertiesChange(self):
        from ab.org.allbinary.media.image.ImageUnifierCell import ImageUnifierCell
        from ab.org.allbinary.media.image.ImageUnifierProperties import ImageUnifierProperties
        if __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.rowsJTextField.getText()) > 0 and __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.columnsJTextField.getText()) > 0 and __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.cellWidthJTextField.getText()) > 0 and __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.cellHeightJTextField.getText()) > 0:
            self.imageUnifierProperties = ImageUnifierProperties()
            self.imageUnifierProperties.setRows(int(self.rowsJTextField.getText()))
            self.imageUnifierProperties.setColumns(int(self.columnsJTextField.getText()))
            imageUnifierCell = ImageUnifierCell(int(self.cellWidthJTextField.getText()), int(self.cellHeightJTextField.getText()))
            self.imageUnifierProperties.setImageUnifierCell(imageUnifierCell)
            cellRatio = (java_fdiv(float(imageUnifierCell.getWidth()), float(imageUnifierCell.getHeight())))
            cellRatioString = unicode(float(cellRatio))
            if len(cellRatioString) > 4:
                cellRatioString = java_substring(cellRatioString, 0, 4)
            self.cellRatioJTextField.setText(cellRatioString)
            self.updateImage()
    

    def initComponents(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        commonPhoneStrings = CommonPhoneStrings.getInstance()
        self.jScrollPane1 = JScrollPane()
        self.imageJList = JList()
        self.jScrollPane2 = JScrollPane()
        self.jPanel1 = JPanel()
        self.jButton1 = JButton()
        self.upJButton = JButton()
        self.downJButton = JButton()
        self.fudgeItJButton = JButton()
        self.jLabel2 = JLabel()
        self.columnsJTextField = JTextField()
        self.jLabel1 = JLabel()
        self.rowsJTextField = JTextField()
        self.jLabel3 = JLabel()
        self.cellWidthJTextField = JTextField()
        self.jLabel4 = JLabel()
        self.cellHeightJTextField = JTextField()
        self.jLabel5 = JLabel()
        self.cellRatioJTextField = JTextField()
        self.jLabel6 = JLabel()
        self.avgRatioJTextField = JTextField()
        self.jButton2 = JButton()
        self.jButtonOrder = JButton()
        self.setMinimumSize(Dimension(500, 375))
        self.setPreferredSize(Dimension(0, 0))
        self.imageJList.setMinimumSize(Dimension(50, 0))
        self.jScrollPane1.setViewportView(self.imageJList)
        self.jButton1.setText("Save")
        _java_listener_owner = self
        class _JavaListenerN71869(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jButton1ActionPerformed") else _java_listener_owner).jButton1ActionPerformed(evt)
        self.jButton1.addActionListener(_JavaListenerN71869()
            )
        self.upJButton.setText("Up")
        _java_listener_owner = self
        class _JavaListenerN72008(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "upJButtonActionPerformed") else _java_listener_owner).upJButtonActionPerformed(evt)
        self.upJButton.addActionListener(_JavaListenerN72008()
            )
        self.downJButton.setText("Down")
        _java_listener_owner = self
        class _JavaListenerN72147(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "downJButtonActionPerformed") else _java_listener_owner).downJButtonActionPerformed(evt)
        self.downJButton.addActionListener(_JavaListenerN72147()
            )
        self.fudgeItJButton.setText("Fudge It!")
        _java_listener_owner = self
        class _JavaListenerN72286(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "fudgeItJButtonActionPerformed") else _java_listener_owner).fudgeItJButtonActionPerformed(evt)
        self.fudgeItJButton.addActionListener(_JavaListenerN72286()
            )
        self.jLabel2.setText("Columns:")
        self.columnsJTextField.setText(commonPhoneStrings.TWO)
        _java_listener_owner = self
        class _JavaListenerN72467(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "columnsJTextFieldActionPerformed") else _java_listener_owner).columnsJTextFieldActionPerformed(evt)
        self.columnsJTextField.addActionListener(_JavaListenerN72467()
            )
        _java_listener_owner = self
        class _JavaListenerN72576(PropertyChangeListener):
            
            

            @java_hints(evt="PropertyChangeEvent")
            def propertyChange(self, evt):
                (self if hasattr(self, "columnsJTextFieldPropertyChange") else _java_listener_owner).columnsJTextFieldPropertyChange(evt)
        self.columnsJTextField.addPropertyChangeListener(_JavaListenerN72576()
            )
        _java_listener_owner = self
        class _JavaListenerN72685(KeyAdapter):
            
            

            @java_hints(evt="KeyEvent")
            def keyPressed(self, evt):
                (self if hasattr(self, "columnsJTextFieldKeyPressed") else _java_listener_owner).columnsJTextFieldKeyPressed(evt)
            

            @java_hints(evt="KeyEvent")
            def keyTyped(self, evt):
                (self if hasattr(self, "columnsJTextFieldKeyTyped") else _java_listener_owner).columnsJTextFieldKeyTyped(evt)
        self.columnsJTextField.addKeyListener(_JavaListenerN72685()
            )
        self.jLabel1.setText("Rows:")
        self.rowsJTextField.setText(commonPhoneStrings.TWO)
        _java_listener_owner = self
        class _JavaListenerN72934(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "rowsJTextFieldActionPerformed") else _java_listener_owner).rowsJTextFieldActionPerformed(evt)
        self.rowsJTextField.addActionListener(_JavaListenerN72934()
            )
        self.jLabel3.setText("Cell Width:")
        self.cellWidthJTextField.setText("200")
        _java_listener_owner = self
        class _JavaListenerN73103(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "cellWidthJTextFieldActionPerformed") else _java_listener_owner).cellWidthJTextFieldActionPerformed(evt)
        self.cellWidthJTextField.addActionListener(_JavaListenerN73103()
            )
        self.jLabel4.setText("Cell Height:")
        self.cellHeightJTextField.setText("150")
        _java_listener_owner = self
        class _JavaListenerN73272(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "cellHeightJTextFieldActionPerformed") else _java_listener_owner).cellHeightJTextFieldActionPerformed(evt)
        self.cellHeightJTextField.addActionListener(_JavaListenerN73272()
            )
        self.jLabel5.setText("Cell Ratio:")
        self.cellRatioJTextField.setEditable(False)
        self.jLabel6.setText("Avg Image Ratio:")
        self.avgRatioJTextField.setEditable(False)
        self.jButton2.setText(self.commonStrings.UPDATE)
        _java_listener_owner = self
        class _JavaListenerN73546(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jButton2ActionPerformed") else _java_listener_owner).jButton2ActionPerformed(evt)
        self.jButton2.addActionListener(_JavaListenerN73546()
            )
        self.jButtonOrder.setText("Order")
        _java_listener_owner = self
        class _JavaListenerN73685(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "jButtonOrderActionPerformed") else _java_listener_owner).jButtonOrderActionPerformed(evt)
        self.jButtonOrder.addActionListener(_JavaListenerN73685()
            )
        jPanel1Layout = GroupLayout(self.jPanel1)
        self.jPanel1.setLayout(jPanel1Layout)
        jPanel1Layout.setHorizontalGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(GroupLayout.Alignment.TRAILING, jPanel1Layout.createSequentialGroup().addContainerGap().addGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.TRAILING).addComponent(self.jButton1, GroupLayout.DEFAULT_SIZE, 151, 32767).addGroup(jPanel1Layout.createSequentialGroup().addComponent(self.upJButton, GroupLayout.PREFERRED_SIZE, 71, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, 10, 32767).addComponent(self.downJButton, GroupLayout.PREFERRED_SIZE, 70, GroupLayout.PREFERRED_SIZE)).addComponent(self.fudgeItJButton, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addGroup(GroupLayout.Alignment.LEADING, jPanel1Layout.createSequentialGroup().addComponent(self.jLabel3).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, 99, GroupLayout.PREFERRED_SIZE)).addGroup(GroupLayout.Alignment.LEADING, jPanel1Layout.createSequentialGroup().addComponent(self.jLabel4).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, 96, GroupLayout.PREFERRED_SIZE)).addComponent(self.avgRatioJTextField, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addComponent(self.jLabel6, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addComponent(self.cellRatioJTextField, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addComponent(self.jLabel5, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addComponent(self.cellHeightJTextField, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addComponent(self.cellWidthJTextField, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addComponent(self.jButton2, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 151, 32767).addGroup(GroupLayout.Alignment.LEADING, jPanel1Layout.createSequentialGroup().addGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.jLabel2).addComponent(self.jLabel1)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.rowsJTextField, GroupLayout.DEFAULT_SIZE, 103, 32767).addGroup(jPanel1Layout.createSequentialGroup().addComponent(self.columnsJTextField, GroupLayout.DEFAULT_SIZE, 102, 32767).addGap(1, 1, 1)))).addComponent(self.jButtonOrder, GroupLayout.DEFAULT_SIZE, 151, 32767)).addContainerGap()))
        jPanel1Layout.setVerticalGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(jPanel1Layout.createSequentialGroup().addContainerGap().addComponent(self.jButton1).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.upJButton).addComponent(self.downJButton)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jButtonOrder).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.fudgeItJButton).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel2).addComponent(self.columnsJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel1).addComponent(self.rowsJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel3).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.cellWidthJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel4).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.cellHeightJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jButton2).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel5).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, GroupLayout.DEFAULT_SIZE, 32767).addComponent(self.cellRatioJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addGap(7, 7, 7).addComponent(self.jLabel6).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.avgRatioJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addGap(66, 66, 66)))
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jScrollPane1, GroupLayout.PREFERRED_SIZE, 84, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jPanel1, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jScrollPane2, GroupLayout.DEFAULT_SIZE, 527, 32767)))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(GroupLayout.Alignment.TRAILING, layout.createSequentialGroup().addGroup(layout.createParallelGroup(GroupLayout.Alignment.TRAILING).addComponent(self.jPanel1, GroupLayout.Alignment.LEADING, 0, 445, 32767).addComponent(self.jScrollPane2, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 445, 32767).addComponent(self.jScrollPane1, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 445, 32767)).addContainerGap()))
    

    @java_hints(evt="ActionEvent")
    def jButton2ActionPerformed(self, evt):
        self.updateOnPropertiesChange()
    

    @java_hints(evt="KeyEvent")
    def columnsJTextFieldKeyPressed(self, evt):
        pass
    

    @java_hints(evt="KeyEvent")
    def columnsJTextFieldKeyTyped(self, evt):
        pass
    

    @java_hints(evt="PropertyChangeEvent")
    def columnsJTextFieldPropertyChange(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def fudgeItJButtonActionPerformed(self, evt):
        self.updateImageWithFudgedImages()
    

    @java_hints(evt="ActionEvent")
    def cellHeightJTextFieldActionPerformed(self, evt):
        self.updateOnPropertiesChange()
    

    @java_hints(evt="ActionEvent")
    def cellWidthJTextFieldActionPerformed(self, evt):
        self.updateOnPropertiesChange()
    

    @java_hints(evt="ActionEvent")
    def columnsJTextFieldActionPerformed(self, evt):
        self.updateOnPropertiesChange()
    

    @java_hints(evt="ActionEvent")
    def rowsJTextFieldActionPerformed(self, evt):
        self.updateOnPropertiesChange()
    

    @java_hints(evt="ActionEvent")
    def jButton1ActionPerformed(self, evt):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        try:
            fileArray = self.imageProcessorInput.getFiles()
            file = fileArray[0]
            filePath = file.getAbsolutePath()
            extensionIndex = filePath.find(self.imageStrings.PNG_EXTENSION)
            filePath = unicode(StringMaker().append(java_substring(filePath, 0, extensionIndex)).append(CommonSeps.getInstance().UNDERSCORE).appendint(self.imageUnifierProperties.getColumns()).append("_By_").appendint(self.imageUnifierProperties.getRows()).append("_Unified").append(self.imageStrings.PNG_EXTENSION))
            self.logUtil.putF("New File Path: " + (filePath if filePath is not None else "null"), self, StringUtil.getInstance().EMPTY_STRING)
            outputFile = File(filePath)
            ImagePersistanceUtil.getInstance().saveWithBatik(FileWrapperUtil.wrapFile(outputFile), self.result)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "jButton1ActionPerformed", e)
    

    @java_hints(evt="ActionEvent")
    def downJButtonActionPerformed(self, evt):
        index = self.imageJList.getSelectedIndex()
        defaultListModel = self.imageJList.getModel()
        if index >= 0 and (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < defaultListModel.size():
            indexedImageIcon = defaultListModel.remove(index)
            defaultListModel.insertElementAt(indexedImageIcon, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.imageJList.setSelectedIndex((_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.updateImage()
    

    @java_hints(evt="ActionEvent")
    def upJButtonActionPerformed(self, evt):
        index = self.imageJList.getSelectedIndex()
        if index > 0:
            defaultListModel = self.imageJList.getModel()
            indexedImageIcon = defaultListModel.remove(index)
            defaultListModel.insertElementAt(indexedImageIcon, (_jw if [_jw for _jw in (index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.imageJList.setSelectedIndex((_jw if [_jw for _jw in (index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.updateImage()
    

    @java_hints(evt="ActionEvent")
    def jButtonOrderActionPerformed(self, evt):
        defaultListModel = self.imageJList.getModel()
        size = defaultListModel.size()
        last = (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        for index in range(last, 0 - 1, -1):
            indexedImageIcon = defaultListModel.remove(last)
            defaultListModel.insertElementAt(indexedImageIcon, (_jw if [_jw for _jw in (last - index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        if size > 0:
            self.imageJList.setSelectedIndex(0)
            self.updateImage()
    

    def getImageProcessorInput(self):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        return self.imageProcessorInput
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def setImageProcessorInput(self, imageProcessorInput):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        self.imageProcessorInput = imageProcessorInput
        self.init()
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.File import File
# from javax.swing.DefaultListModel import DefaultListModel
# from javax.swing.ImageIcon import ImageIcon
# from javax.swing.Icon import Icon
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.FileWrapperUtil import FileWrapperUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.image.ImagePersistanceUtil import ImagePersistanceUtil
# from org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
# from org.allbinary.media.image.ImageStrings import ImageStrings
# from org.allbinary.media.image.ImageUnifierCell import ImageUnifierCell
# from org.allbinary.media.image.ImageUnifierProperties import ImageUnifierProperties
# from org.allbinary.media.image.ImageUnifierUtil import ImageUnifierUtil
# from org.allbinary.media.image.ImageUtil import ImageUtil
# from org.allbinary.media.image.ImagesRatioUtil import ImagesRatioUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.Dimension import Dimension
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from java.awt.event.KeyAdapter import KeyAdapter
# from java.awt.event.KeyEvent import KeyEvent
# from java.beans.PropertyChangeEvent import PropertyChangeEvent
# from java.beans.PropertyChangeListener import PropertyChangeListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton
# from javax.swing.JLabel import JLabel
# from javax.swing.JList import JList
# from javax.swing.JScrollPane import JScrollPane
# from javax.swing.JTextField import JTextField
# from javax.swing.LayoutStyle import LayoutStyle


