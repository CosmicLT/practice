import React from 'react'
import flowers from '../assets/flowers.jpeg'
const Usercard= () => {
  return (
    <div className='user-container'>
       <p id='user title'> kanishk jain</p>
       <img id='user-img' src= {flowers} alt='kj'></img>
       <p id='user-desc '>description of kanishk jain  </p>
    </div>
  )
}

export default  Usercard